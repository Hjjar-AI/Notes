#!/usr/bin/env python3
"""Hosted Android build, inspection and signing for the kit's configured checkout."""

import argparse
from collections import Counter
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / ".github/android-ci.json"
OUT = ROOT / "ci-evidence"
TASK = re.compile(r":(?:[A-Za-z0-9_.-]+:)*[A-Za-z][A-Za-z0-9_]*")
PACKAGE = re.compile(r"[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z][A-Za-z0-9_]*)+")
HEX = re.compile(r"[0-9a-f]{64}")
APPLICATIONS = ("primary", "secondary")


def run(args, **kwargs):
    return subprocess.run(args, cwd=ROOT, check=True, text=True, **kwargs)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def relative(value, base=ROOT):
    path = Path(value)
    result = (base / path).resolve()
    if path.is_absolute() or ".." in path.parts or not result.is_relative_to(base):
        raise ValueError("Configured path leaves its base directory")
    return result


def hosted():
    if os.environ.get("GITHUB_ACTIONS") != "true" or sys.platform != "linux":
        raise ValueError("Select an authorized Linux GitHub Actions run")
    return Path(os.environ["RUNNER_TEMP"]).resolve()


def output(key, value):
    if "\n" in value or "\r" in value:
        raise ValueError("Invalid output")
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as stream:
        stream.write(f"{key}={value}\n")


def summary(lines):
    text = "\n".join(lines) + "\n"
    OUT.mkdir(exist_ok=True)
    with (OUT / "summary.md").open("a", encoding="utf-8") as stream:
        stream.write(text)
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8") as stream:
        stream.write(text)


def validate_config(require_configured=True):
    config = read_json(CONFIG)
    if require_configured and config.get("configured") is not True:
        raise ValueError("Review .github/android-ci.json and set configured=true")
    gradle = relative(config["gradle_root"])
    if not re.fullmatch(r"\d{1,2}", config["java"]):
        raise ValueError("Use an explicit Java major")
    if type(config["compile_sdk"]) is not int or not 21 <= config["compile_sdk"] <= 100:
        raise ValueError("Use a stable numeric Android platform")
    if not re.fullmatch(r"\d+\.\d+\.\d+", config["build_tools"]):
        raise ValueError("Use an explicit stable Build Tools revision")
    if type(config["max_workers"]) is not int or not 1 <= config["max_workers"] <= 8:
        raise ValueError("max_workers must be an integer from 1 to 8")
    if any(not re.fullmatch(r"-P[A-Za-z][A-Za-z0-9_.-]*=[A-Za-z0-9_.-]+", arg)
           for arg in config["gradle_args"]):
        raise ValueError("Use only reviewed simple -Pname=value arguments")
    required = {"compile-debug", "compile-release", "jvm", "lint", "codeql"}
    if set(config["tasks"]) != required:
        raise ValueError("Keep task keys for all supported operations, using [] when inapplicable")
    if type(config["retry_dependency_429"]) is not bool:
        raise ValueError("retry_dependency_429 must be a boolean")
    for name, tasks in config["tasks"].items():
        if not isinstance(tasks, list) or any(not TASK.fullmatch(task) for task in tasks):
            raise ValueError(f"Invalid Gradle task list for {name}")
    apps = config["apps"]
    if apps and ("primary" not in apps or set(apps) - set(APPLICATIONS)):
        raise ValueError("Define a primary app with optional secondary, or no apps for a library profile")
    for app in apps.values():
        if "debug" not in app or set(app) - {"debug", "release"}:
            raise ValueError("An app requires a debug variant and may have a release variant")
        for variant in app.values():
            if not TASK.fullmatch(variant["task"]) or not PACKAGE.fullmatch(variant["package_id"]):
                raise ValueError("Invalid APK task or Android applicationId")
            if not 1 <= variant["min_sdk"] <= variant["target_sdk"] <= config["compile_sdk"]:
                raise ValueError("Invalid min/target/compile SDK relationship")
            if type(variant.get("require_no_internet", False)) is not bool:
                raise ValueError("require_no_internet must be a boolean")
            relative(variant["apk"], gradle)
            if variant.get("mapping"):
                relative(variant["mapping"], gradle)
    for reports in config["reports"].values():
        for name, pattern in reports.items():
            if not re.fullmatch(r"[A-Za-z0-9_.-]+", name) or name in (".", ".."):
                raise ValueError("Invalid report label")
            relative(pattern, gradle)
    for name in config["version_files"]:
        relative(name)
    return config


def sdk(config, executable):
    return str(Path(os.environ["ANDROID_HOME"]) / "build-tools" / config["build_tools"] / executable)


def public_sdk_env():
    secret_names = {"ANDROID_KEYSTORE_B64", "ANDROID_KEY_ALIAS", "ANDROID_STORE_PASSWORD", "ANDROID_KEY_PASSWORD"}
    return {key: value for key, value in os.environ.items() if key not in secret_names}


def check_wrapper(gradle):
    wrapper_dir = gradle / "gradle/wrapper"
    value = (wrapper_dir / "gradle-wrapper.properties").read_text(encoding="utf-8")
    if not re.search(r"^distributionSha256Sum=[a-fA-F0-9]{64}$", value, re.M):
        raise ValueError("Pin the Gradle distribution SHA-256")
    if not re.search(r"^distributionUrl=https(?:\\)?:[/]{2}", value, re.M):
        raise ValueError("Use a pinned HTTPS Gradle distribution URL")
    if not (wrapper_dir / "gradle-wrapper.jar").is_file() or not os.access(gradle / "gradlew", os.X_OK):
        raise ValueError("Commit the wrapper and mark gradlew executable")


def dependency_429(text):
    sections = re.findall(
        r"^\* What went wrong:\n(.*?)(?=^\* (?:Try|Exception is)|^={5,}|\Z)", text, re.M | re.S
    )
    if not sections or re.search(r"^e: |error: |There were failing tests", text, re.M):
        return False
    for section in sections:
        lines = [line for line in section.splitlines() if line.strip()]
        if len(lines) < 2 or not lines[0].startswith("Execution failed for task "):
            return False
        causes = [re.fullmatch(r"( *)> (.+)", line) for line in lines[1:]]
        if any(cause is None for cause in causes) or causes[0][1]:
            return False
        for index, cause in enumerate(causes):
            indent, message = cause.groups()
            if not indent and not message.startswith("Could not resolve "):
                return False
            child = index + 1 < len(causes) and len(causes[index + 1][1]) > len(indent)
            if not child and "Received status code 429 from server:" not in message:
                return False
    return True


def gradle_run(config, tasks, label, *, flags=(), retry=False, env=None):
    raw = hosted() / "android-ci-raw"
    raw.mkdir(exist_ok=True)
    path = relative(config["gradle_root"])
    check_wrapper(path)
    frozen = {name: digest(relative(name)) for name in config["version_files"]}
    command = [
        str(path / "gradlew"), "--no-daemon", "--no-parallel", "--console=plain",
        f"--max-workers={config['max_workers']}", *config["gradle_args"], *flags, *tasks,
    ]
    limit = 3 if retry and config["retry_dependency_429"] is True else 1
    for attempt in range(1, limit + 1):
        log = raw / f"{label}-attempt-{attempt}.log"
        if {name: digest(relative(name)) for name in frozen} != frozen:
            raise ValueError("Version inputs changed before Gradle")
        with log.open("xb") as stream:
            code = subprocess.run(command, cwd=path, env=env, stdout=stream, stderr=subprocess.STDOUT).returncode
        summary([f"- {label}, attempt {attempt}. Gradle exit {code}."])
        run(["git", "diff", "--quiet", "HEAD", "--"])
        if {name: digest(relative(name)) for name in frozen} != frozen:
            raise ValueError("Version inputs changed during Gradle")
        if code <= 0 or attempt == limit or not dependency_429(log.read_text(errors="replace")):
            return code
        # Short 20/40-second waits can remain inside a Maven throttle window.
        time.sleep(120 * attempt)
    raise ValueError("Gradle did not return an exit status")


def checked_tasks(config, operation):
    tasks = config["tasks"][operation]
    if not tasks:
        raise ValueError(f"Configure a nonempty task list for {operation}")
    return tasks


def report(config, kind):
    raw = hosted() / "android-ci-raw" / kind
    gradle = relative(config["gradle_root"])
    columns = ("tests", "failures", "errors", "skipped") if kind == "jvm" else (
        "fatal", "error", "warning", "information", "other",
    )
    lines = [f"\n## {kind.upper()} report counts", "",
             "| Module | " + " | ".join(columns) + " | Evidence |",
             "| " + " | ".join(["---"] * (len(columns) + 2)) + " |"]
    reports = config["reports"][kind]
    ok = bool(reports)
    for module, pattern in reports.items():
        paths = sorted(path for path in gradle.glob(pattern) if path.is_file()
                       and not path.is_symlink() and path.resolve().is_relative_to(gradle))
        counts = Counter()
        status = "present"
        try:
            if not paths:
                raise FileNotFoundError
            destination = raw / module
            destination.mkdir(parents=True, exist_ok=True)
            for index, path in enumerate(paths):
                shutil.copyfile(path, destination / f"{index + 1}-{path.name}")
                root = ET.parse(path).getroot()
                if kind == "jvm" and root.tag == "testsuite":
                    values = {key: int(root.attrib[key]) for key in columns}
                    if min(values.values()) < 0 or sum(values[key] for key in columns[1:]) > values["tests"]:
                        raise ValueError("Invalid JUnit counts")
                    counts.update(values)
                elif kind == "lint" and root.tag == "issues":
                    for issue in root.findall("issue"):
                        severity = issue.attrib["severity"].lower()
                        severity = "information" if severity == "informational" else severity
                        counts[severity if severity in columns else "other"] += 1
                else:
                    raise ValueError("Unexpected report format")
            if kind == "jvm" and counts["tests"] <= counts["skipped"]:
                status = "no executed cases"
            if any(counts[key] for key in ("fatal", "error", "failures", "errors")):
                status = "failures reported"
        except FileNotFoundError:
            status = "missing"
        except (ET.ParseError, KeyError, OSError, ValueError):
            status = "invalid"
        ok &= status == "present"
        fields = [str(counts[key]) if status not in ("missing", "invalid") else "—" for key in columns]
        lines.append("| " + " | ".join([module, *fields, status]) + " |")
    summary(lines + ["", "Counts describe XML results. Device, visual and live-service acceptance have separate evidence."])
    return ok


def verify(config, operation):
    selections = ("compile-debug", "compile-release", "jvm") if operation == "all" else (operation,)
    for selection in selections:
        code = gradle_run(config, checked_tasks(config, selection), selection,
                          retry=selection.startswith("compile") and operation != "all")
        reports_ok = report(config, "jvm") if selection == "jvm" else True
        if code or not reports_ok:
            return 1
    return 0


def variant_for(config, application, mode):
    return config["apps"][application][mode]


def inspect(config, variant, path, mode):
    badging = run([sdk(config, "aapt"), "dump", "badging", str(path)],
                  env=public_sdk_env(), capture_output=True, timeout=60).stdout
    identity = re.search(
        r"^package: name='([^']+)' versionCode='(\d+)' versionName='([^']*)'", badging, re.M
    )
    if not identity or identity[1] != variant["package_id"]:
        raise ValueError("APK package identity differs from configuration")
    for key, tag in (("min_sdk", "sdkVersion"), ("target_sdk", "targetSdkVersion")):
        if not re.search(rf"^{tag}:'{variant[key]}'$", badging, re.M):
            raise ValueError("APK SDK differs from configuration")
    if bool(re.search(r"^application-debuggable(?:\s|$)", badging, re.M)) != (mode == "debug"):
        raise ValueError("APK debuggable flag differs from selected variant")
    run([sdk(config, "zipalign"), "-c", "4", str(path)],
        env=public_sdk_env(), capture_output=True, timeout=60)
    with zipfile.ZipFile(path) as apk:
        names = set(apk.namelist())
        if "AndroidManifest.xml" not in names:
            raise ValueError("APK has no AndroidManifest.xml")
        abis = sorted({name.split("/")[1] for name in names
                       if re.fullmatch(r"lib/[^/]+/[^/]+\.so", name)})
    if variant.get("require_no_internet") is True and "android.permission.INTERNET" in badging:
        raise ValueError("Offline variant requests Internet permission")
    return {"package": identity[1], "version_code": int(identity[2]), "version_name": identity[3],
            "min_sdk": variant["min_sdk"], "target_sdk": variant["target_sdk"], "native_abis": abis}


def fingerprints(config, path):
    result = subprocess.run(
        [sdk(config, "apksigner"), "verify", "--print-certs", str(path)],
        capture_output=True, text=True, env=public_sdk_env(), timeout=60,
    )
    if result.returncode:
        return []
    values = re.findall(r"^Signer #\d+ certificate SHA-256 digest: ([a-fA-F0-9]{64})$", result.stdout, re.M)
    if not values:
        raise ValueError("APK signature verified without a recognized signer receipt")
    return [value.lower() for value in values]


def provenance():
    return {"repository": os.environ["GITHUB_REPOSITORY"], "commit": os.environ["GITHUB_SHA"],
            "run": os.environ["GITHUB_RUN_ID"], "attempt": os.environ["GITHUB_RUN_ATTEMPT"]}


def artifact(directory, receipt):
    write_json(directory / "receipt.json", receipt)
    assets = sorted(path for path in directory.iterdir() if path.is_file())
    (directory / "SHA256SUMS").write_text(
        "".join(f"{digest(path)}  {path.name}\n" for path in assets), encoding="utf-8"
    )


def build(config, mode, selection):
    apps = tuple(config["apps"]) if selection == "both" else (selection,)
    if selection == "both" and set(apps) != set(APPLICATIONS):
        raise ValueError("Define two APK targets to select both")
    variants = [(app, variant_for(config, app, mode)) for app in apps]
    gradle = relative(config["gradle_root"])
    for app, variant in variants:
        label = f"{mode}-{app}"
        if gradle_run(config, [variant["task"]], label, retry=True):
            return 1
        candidates = [path for path in gradle.glob(variant["apk"]) if path.is_file()
                      and not path.is_symlink() and path.resolve().is_relative_to(gradle)]
        if len(candidates) != 1:
            raise ValueError(f"{label} requires exactly one configured APK output")
        apk = candidates[0]
        info = inspect(config, variant, apk, mode)
        signers = fingerprints(config, apk)
        if bool(signers) != (mode == "debug"):
            raise ValueError("Expected a verified debug APK or an unsigned release candidate")
        directory = OUT / label
        directory.mkdir(parents=True)
        package = directory / "application.apk"
        shutil.copyfile(apk, package)
        if variant.get("mapping"):
            shutil.copyfile(relative(variant["mapping"], gradle), directory / "mapping.txt")
        artifact(directory, {**provenance(), **info, "application": app, "mode": mode,
                             "sha256": digest(package), "signers": signers})
        summary([f"- Inspected {label} APK. SHA-256: {digest(package)}."])
    return 0


def sign(config, mode, app):
    scratch = hosted()
    if os.environ["GITHUB_REF"] != "refs/heads/" + os.environ["CI_DEFAULT_BRANCH"]:
        raise ValueError("Signing requires the default branch")
    variant = variant_for(config, app, mode)
    source = OUT / "signing-input"
    apk = source / "application.apk"
    receipt = read_json(source / "receipt.json")
    if apk.is_symlink() or any(receipt[key] != value for key, value in provenance().items()):
        raise ValueError("Signing input provenance mismatch")
    if (receipt["application"], receipt["mode"], receipt["sha256"]) != (app, mode, digest(apk)):
        raise ValueError("Signing input does not match the authorized artifact")
    assets = [apk, source / "receipt.json"]
    if variant.get("mapping"):
        assets.append(source / "mapping.txt")
    if any(path.is_symlink() for path in assets):
        raise ValueError("Unexpected signing input path")
    manifest = "".join(f"{digest(path)}  {path.name}\n" for path in sorted(assets))
    if (source / "SHA256SUMS").read_text(encoding="utf-8") != manifest:
        raise ValueError("Signing input manifest mismatch")
    metadata = inspect(config, variant, apk, mode)
    if any(receipt[key] != value for key, value in metadata.items()):
        raise ValueError("Packaged APK disagrees with its build receipt")
    if fingerprints(config, apk) != receipt["signers"]:
        raise ValueError("Packaged APK differs from its signer receipt")
    expected = os.environ["ANDROID_CERT_SHA256"].lower().replace(":", "").strip()
    if not HEX.fullmatch(expected):
        raise ValueError("Configure the public signing certificate SHA-256")
    with tempfile.TemporaryDirectory(prefix="android-sign-", dir=scratch) as temp:
        secret = Path(temp) / "keystore"
        fd = os.open(secret, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "wb") as stream:
            stream.write(base64.b64decode("".join(os.environ["ANDROID_KEYSTORE_B64"].split()), validate=True))
        signed = Path(temp) / "application.apk"
        env = {key: value for key, value in os.environ.items() if key != "ANDROID_KEYSTORE_B64"}
        run([sdk(config, "apksigner"), "sign", "--ks", str(secret),
             "--ks-key-alias", os.environ["ANDROID_KEY_ALIAS"], "--ks-pass", "env:ANDROID_STORE_PASSWORD",
             "--key-pass", "env:ANDROID_KEY_PASSWORD", "--v4-signing-enabled", "false",
             "--out", str(signed), str(apk)], env=env, capture_output=True, timeout=120)
        if fingerprints(config, signed) != [expected] or inspect(config, variant, signed, mode) != metadata:
            raise ValueError("Output signer or APK identity mismatch")
        target = OUT / "signed"
        target.mkdir()
        shutil.copyfile(signed, target / "application.apk")
        if variant.get("mapping"):
            shutil.copyfile(source / "mapping.txt", target / "mapping.txt")
        artifact(target, {**receipt, "source_apk_sha256": receipt["sha256"],
                          "sha256": digest(signed), "signers": [expected]})
    summary(["Verified signed APK artifact and recorded the expected public certificate."])


def tooling(config):
    flags = ("--configuration-cache", "--no-build-cache")
    for label in ("cache-first", "cache-second"):
        if gradle_run(config, ["help"], label, flags=flags):
            return 1
    log = hosted() / "android-ci-raw/cache-second-attempt-1.log"
    if not re.search(r"Reusing configuration cache|Configuration cache entry reused", log.read_text(errors="replace")):
        raise ValueError("Second invocation did not show configuration-cache reuse")
    variant = variant_for(config, "primary", "debug")
    return gradle_run(config, [variant["task"]], "assemble-dry-run", flags=(*flags, "--dry-run"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("validate", "setup", "verify", "lint", "codeql", "build", "sign", "tooling"))
    parser.add_argument("values", nargs="*")
    args = parser.parse_args()
    arity = {"verify": 1, "build": 2, "sign": 2}.get(args.operation, 0)
    if len(args.values) != arity:
        parser.error("Unexpected operation arguments")
    if args.operation == "verify" and args.values[0] not in ("compile-debug", "compile-release", "jvm", "all"):
        parser.error("Unknown verification selection")
    if args.operation in ("build", "sign"):
        mode, app = args.values
        apps = (*APPLICATIONS, "both") if args.operation == "build" else APPLICATIONS
        if mode not in ("debug", "release") or app not in apps:
            parser.error("Unknown APK variant or application selection")
    config = validate_config(require_configured=args.operation != "validate")
    if args.operation == "validate":
        print("Android CI configuration schema accepted")
        return 0
    hosted()
    if args.operation == "setup":
        for key in ("java", "compile_sdk", "build_tools"):
            output(key, str(config[key]))
        if os.environ.get("CI_SETUP_GRADLE") == "true":
            gradle = relative(config["gradle_root"])
            check_wrapper(gradle)
            output("gradle_root", str(gradle.relative_to(ROOT)))
            output("wrapper_properties_sha256", digest(gradle / "gradle/wrapper/gradle-wrapper.properties"))
    elif args.operation == "verify":
        return verify(config, args.values[0])
    elif args.operation == "lint":
        result = gradle_run(config, checked_tasks(config, "lint"), "production-lint", flags=(
            "--continue", "-I", str(ROOT / ".github/scripts/production-lint.init.gradle"),
        ))
        return int(not report(config, "lint") or bool(result))
    elif args.operation == "codeql":
        return gradle_run(config, checked_tasks(config, "codeql"), "codeql",
                          flags=("--no-build-cache", "--rerun-tasks", "--no-configuration-cache"))
    elif args.operation == "build":
        return build(config, *args.values)
    elif args.operation == "sign":
        sign(config, *args.values)
    elif args.operation == "tooling":
        return tooling(config)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError, IndexError, subprocess.SubprocessError, zipfile.BadZipFile):
        if len(sys.argv) > 1 and sys.argv[1] == "sign":
            sys.exit("Signing stopped. Check the selected artifact, environment and certificate. Private details withheld.")
        sys.exit("Android CI stopped. Check configuration, selected outputs and retained evidence.")
