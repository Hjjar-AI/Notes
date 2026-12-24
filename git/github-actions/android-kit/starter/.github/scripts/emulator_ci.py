#!/usr/bin/env python3
"""Startup smoke on one fresh, workflow-owned Linux emulator."""

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET

from android_ci import (OUT, build, digest, hosted, output, read_json, summary, validate_config,
                        variant_for, write_json)

SERIAL = "emulator-5554"


def adb(*arguments, timeout=30, check=True):
    return subprocess.run(["adb", "-s", SERIAL, *arguments], capture_output=True, check=check, timeout=timeout)


def owned(api):
    if os.environ.get("RUNNER_ENVIRONMENT") != "github-hosted":
        raise ValueError("An ephemeral GitHub-hosted runner is required")
    connected = subprocess.run(["adb", "devices"], capture_output=True, check=True, text=True, timeout=30)
    devices = [line.split() for line in connected.stdout.splitlines()[1:] if line.strip()]
    if devices != [[SERIAL, "device"]]:
        raise ValueError("Exactly the workflow emulator must be attached")
    if adb("emu", "avd", "name").stdout.decode().splitlines()[0] != f"android-ci-api-{api}":
        raise ValueError("Unexpected AVD name")
    properties = {name: adb("shell", "getprop", name).stdout.strip().decode() for name in
                  ("ro.build.version.sdk", "ro.kernel.qemu", "sys.boot_completed")}
    if properties != {"ro.build.version.sdk": str(api), "ro.kernel.qemu": "1", "sys.boot_completed": "1"}:
        raise ValueError("Unexpected emulator platform or boot state")
    if adb("shell", "am", "get-current-user").stdout.strip() != b"0":
        raise ValueError("Expected Android user 0")
    users = adb("shell", "pm", "list", "users").stdout.decode()
    if re.findall(r"UserInfo\{(\d+):", users) != ["0"]:
        raise ValueError("Expected a single disposable Android user")


def validate_emulator(config):
    options = config["emulator"]
    app = options["application"]
    variant = variant_for(config, app, "debug")
    apis = options["apis"]
    if (not isinstance(apis, list) or len(apis) != 2
            or any(type(api) is not int for api in apis)
            or not variant["min_sdk"] <= apis[0] < apis[1] <= 100):
        raise ValueError("Configure lower and upper emulator APIs that support the APK")
    package = variant["package_id"]
    if not re.fullmatch(re.escape(package) + r"/[A-Za-z0-9_.]+", options["activity"]):
        raise ValueError("Configure an explicit launch component for the selected APK")
    if not options["ui_marker"] or options["ui_marker"].startswith("REPLACE_WITH"):
        raise ValueError("Configure an exact visible, non-sensitive startup marker")
    if type(options["screenshot"]) is not bool:
        raise ValueError("screenshot must be a boolean")
    return apis, app, variant, options


def app_absent(package):
    result = adb("shell", "pm", "path", package, check=False)
    if result.returncode not in (0, 1) or result.stderr.strip():
        raise ValueError("Package absence could not be verified")
    return not result.stdout.strip()


def apk_path(package):
    rows = adb("shell", "pm", "path", package).stdout.decode().splitlines()
    if len(rows) != 1 or not re.fullmatch(r"package:/data/app/[A-Za-z0-9+_./=~%-]+\.apk", rows[0]):
        raise ValueError("Expected a single installed APK path")
    return rows[0].removeprefix("package:")


def installed_digest(path):
    with tempfile.TemporaryFile(dir=hosted()) as stream:
        subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", path],
                       stdout=stream, stderr=subprocess.PIPE, check=True, timeout=60)
        stream.seek(0)
        return hashlib.file_digest(stream, "sha256").hexdigest()


def smoke(config, api):
    apis, app, variant, options = validate_emulator(config)
    if api not in apis:
        raise ValueError("Unconfigured emulator API")
    owned(api)
    apk = OUT / f"debug-{app}" / "application.apk"
    receipt = read_json(apk.with_name("receipt.json"))
    package = variant["package_id"]
    if digest(apk) != receipt["sha256"] or not app_absent(package):
        raise ValueError("APK bytes or initial installation state differ from expectations")
    for radio in ("wifi", "data"):
        adb("shell", "svc", radio, "disable")
    for setting in ("wifi_on", "mobile_data"):
        if adb("shell", "settings", "get", "global", setting).stdout.strip() != b"0":
            raise ValueError("Unable to verify disabled radio setting")
    report = {"api": api, "package": package, "apk_sha256": receipt["sha256"], "signers": receipt["signers"],
              "installed_bytes_match": False, "startup_marker_observed": False, "cleanup": "not attempted", "phase": "install"}
    evidence = OUT / "emulator"
    evidence.mkdir()
    path = None
    tree = "/data/local/tmp/android-ci-startup.xml"
    try:
        adb("install", "-t", str(apk), timeout=120)
        report["phase"] = "installed identity"
        candidate = apk_path(package)
        if installed_digest(candidate) != receipt["sha256"]:
            raise ValueError("Installed APK bytes differ from build receipt")
        path = candidate
        report["installed_bytes_match"] = True
        report["phase"] = "launch"
        launch = adb("shell", "am", "start", "-W", "-n", options["activity"], timeout=45).stdout
        if b"Status: ok" not in launch:
            raise ValueError("Activity launch was not confirmed")
        report["phase"] = "marker"
        deadline = time.monotonic() + 75
        while time.monotonic() < deadline:
            adb("shell", "rm", "-f", tree)
            if adb("shell", "uiautomator", "dump", tree, check=False, timeout=20).returncode == 0:
                result = adb("exec-out", "cat", tree, check=False)
                try:
                    root = ET.fromstring(result.stdout)
                except ET.ParseError:
                    root = None
                if root is not None and any(node.get("package") == package and options["ui_marker"] in
                       (node.get("text"), node.get("content-desc")) for node in root.iter("node")):
                    report["startup_marker_observed"] = True
                    break
            time.sleep(2)
        if not report["startup_marker_observed"]:
            raise ValueError("Startup marker was not observed")
        if options["screenshot"]:
            report["phase"] = "screenshot"
            png = adb("exec-out", "screencap", "-p").stdout
            if not png.startswith(b"\x89PNG\r\n\x1a\n"):
                raise ValueError("Invalid screenshot")
            (evidence / "startup.png").write_bytes(png)
        report["phase"] = "capture complete"
    finally:
        try:
            owned(api)
            adb("shell", "rm", "-f", tree)
            if path and apk_path(package) == path and installed_digest(path) == receipt["sha256"]:
                adb("uninstall", package, timeout=60)
                if not app_absent(package):
                    raise ValueError("Unable to confirm cleanup")
                report["cleanup"] = "verified absent"
            elif app_absent(package):
                report["cleanup"] = "already absent"
            else:
                raise ValueError("Ambiguous installation. Disposable runner teardown owns cleanup")
        except (ValueError, subprocess.SubprocessError):
            report["cleanup"] = "incomplete"
        write_json(evidence / "smoke.json", report)
        summary([f"- API {api} startup marker observed: {report['startup_marker_observed']}.",
                 f"- Package cleanup: {report['cleanup']}."])
    return int(report["cleanup"] == "incomplete")


if __name__ == "__main__":
    try:
        hosted()
        config = validate_config()
        apis, app, _, _ = validate_emulator(config)
        operation = sys.argv[1]
        if operation == "plan":
            selection = {"both": apis, "lower": apis[:1], "upper": apis[1:]}[sys.argv[2]]
            output("apis", json.dumps(selection, separators=(",", ":")))
            sys.exit(0)
        if operation == "build":
            sys.exit(build(config, "debug", app))
        if operation == "smoke":
            sys.exit(smoke(config, int(sys.argv[2])))
        raise ValueError("Unknown emulator operation")
    except (IndexError, KeyError, OSError, ValueError, subprocess.SubprocessError):
        sys.exit("Emulator smoke stopped. Check ownership, configuration and sanitized evidence.")
