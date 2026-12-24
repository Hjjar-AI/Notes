#!/usr/bin/env python3
"""Resolve selected public Maven scopes and check exact coordinates with OSV."""

from datetime import date, datetime, timezone
import json
import os
import re
import sys
import urllib.request

from android_ci import OUT, ROOT, gradle_run, hosted, read_json, summary, validate_config, write_json

COORDINATE = re.compile(r"[A-Za-z0-9_.+-]+:[A-Za-z0-9_.+-]+:[A-Za-z0-9_.+-]+")
ADVISORY = re.compile(r"[A-Za-z0-9_.-]+")


def exceptions():
    today = datetime.now(timezone.utc).date()
    approved = {}
    for item in read_json(ROOT / ".github/osv-exceptions.json"):
        coordinate, advisory = item["coordinate"], item["advisory"]
        expiry = date.fromisoformat(item["expires_utc"])
        if not COORDINATE.fullmatch(coordinate) or not ADVISORY.fullmatch(advisory):
            raise ValueError("Invalid exception identity")
        if not isinstance(item["reason"], str) or not item["reason"].strip() or expiry <= today:
            raise ValueError("Expired exception or missing reason")
        if (coordinate, advisory) in approved:
            raise ValueError("Duplicate exception")
        approved[(coordinate, advisory)] = expiry.isoformat()
    return approved


def scan(packages):
    findings = set()
    for start in range(0, len(packages), 100):
        pending = []
        for package in packages[start:start + 100]:
            coordinate = package["name"] + ":" + package["version"]
            if not COORDINATE.fullmatch(coordinate):
                raise ValueError("Unsupported Maven coordinate")
            pending.append((coordinate, {"package": {"ecosystem": "Maven", "name": package["name"]},
                                         "version": package["version"]}))
        tokens = set()
        for page in range(100):
            if not pending:
                break
            request = urllib.request.Request("https://api.osv.dev/v1/querybatch",
                                             data=json.dumps({"queries": [item[1] for item in pending]}).encode(),
                                             headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(request, timeout=45) as response:
                results = json.load(response)["results"]
            if len(results) != len(pending):
                raise ValueError("OSV returned an incomplete batch")
            following = []
            for (coordinate, query), result in zip(pending, results):
                if "error" in result or not set(result) <= {"vulns", "next_page_token"}:
                    raise ValueError("OSV returned an unexpected result")
                for advisory in result.get("vulns", []):
                    if not ADVISORY.fullmatch(advisory["id"]):
                        raise ValueError("Invalid advisory identifier")
                    findings.add((coordinate, advisory["id"]))
                if token := result.get("next_page_token"):
                    if (coordinate, token) in tokens:
                        raise ValueError("OSV repeated a page token")
                    tokens.add((coordinate, token))
                    following.append((coordinate, dict(query, page_token=token)))
            pending = following
        if pending:
            raise ValueError("OSV pagination exceeded bounds")
    return sorted(findings)


def main():
    hosted()
    config = validate_config()
    scopes = config["dependency_scopes"]
    if not scopes or any(not names or not all(re.fullmatch(r"[A-Za-z0-9_.-]+", name) for name in names)
                         for names in scopes.values()):
        raise ValueError("Select explicit public Android runtime and optional processor scopes")
    if os.environ.get("ANDROID_CI_PUBLIC_DEPENDENCIES") != "true":
        raise ValueError("Approve the Maven coordinate disclosure before external scanning")
    approved = exceptions()
    OUT.mkdir(exist_ok=True)
    inventory = hosted() / "android-ci-raw/inventory.json"
    env = dict(os.environ, ANDROID_CI_DEPENDENCY_SCOPES=json.dumps(scopes),
               ANDROID_CI_DEPENDENCY_FILE=str(inventory))
    init = ROOT / ".github/scripts/dependency-inventory.init.gradle"
    if gradle_run(config, [":androidCiInventory"], "inventory",
                  flags=("--no-configuration-cache", "-I", str(init)), env=env):
        raise ValueError("Dependency resolution failed")
    report = read_json(inventory)
    required = {f"{project} {name}" for project, names in scopes.items() for name in names}
    if not report["packages"] or not required <= set(report["scopes"]):
        raise ValueError("Incomplete dependency inventory")
    findings = scan(report["packages"])
    rows = [{"coordinate": coordinate, "advisory": advisory,
             "excepted_until": approved.get((coordinate, advisory))} for coordinate, advisory in findings]
    write_json(OUT / "osv-findings.json", rows)
    active = [row for row in rows if row["excepted_until"] is None]
    summary(["\n## Resolved Maven dependency scan", "",
             f"- Scopes resolved: {len(report['scopes'])}. Coordinates queried: {len(report['packages'])}.",
             f"- Active matches: {len(active)}. Excepted matches: {len(rows) - len(active)}.",
             "- Coverage is limited to the configured scopes and OSV records."])
    return int(bool(active))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError):
        sys.exit("Dependency scan incomplete. Check scope, resolution, exceptions and OSV availability.")
