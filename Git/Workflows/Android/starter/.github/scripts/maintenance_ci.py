#!/usr/bin/env python3
"""Pinned validation tools and read-only workflow/release maintenance."""

from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

from android_ci import OUT, ROOT, hosted, read_json, run, summary, write_json

TOOLS = {
    "actionlint": ("rhysd/actionlint", "actionlint_{version}_linux_amd64.tar.gz"),
    "gitleaks": ("gitleaks/gitleaks", "gitleaks_{version}_linux_x64.tar.gz"),
}
VERSION = re.compile(r"\d+\.\d+\.\d+")
MARKER = re.compile(r"<!-- android-ci-debug:v1 run=(\d+) attempt=(\d+) source=([a-f0-9]{40}) -->")


@contextmanager
def verified_tool(name):
    pins = read_json(ROOT / ".github/ci-tools.json")[name]
    version = pins["version"]
    if platform.machine() != "x86_64" or not VERSION.fullmatch(version):
        raise ValueError("Use a reviewed Linux x86_64 tool pin")
    repo, asset = TOOLS[name]
    asset = asset.format(version=version)
    url = f"https://github.com/{repo}/releases/download/v{version}/{asset}"
    with tempfile.TemporaryDirectory(prefix=f"android-ci-{name}-", dir=hosted()) as directory:
        path = Path(directory)
        with urllib.request.urlopen(url, timeout=60) as response:
            body = response.read(32 * 1024 * 1024 + 1)
        if len(body) > 32 * 1024 * 1024 or hashlib.sha256(body).hexdigest() != pins["sha256"]:
            raise ValueError("Tool archive did not match its reviewed checksum")
        archive = path / "tool.tar.gz"
        archive.write_bytes(body)
        with tarfile.open(archive) as bundle:
            entry = bundle.getmember(name)
            if not entry.isfile() or entry.size > 96 * 1024 * 1024:
                raise ValueError("Unexpected tool archive member")
            executable = path / name
            with bundle.extractfile(entry) as stream:
                executable.write_bytes(stream.read())
        executable.chmod(0o700)
        yield executable


def api(path, *, paginate=False):
    options = ["--paginate", "--slurp"] if paginate else []
    return json.loads(run(["gh", "api", *options, path], capture_output=True, timeout=180).stdout)


def timestamp(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def cutoff(days):
    age = int(days)
    if not 1 <= age <= 365:
        raise ValueError("Use an age between 1 and 365 days")
    return datetime.now(timezone.utc) - timedelta(days=age)


def repository():
    name = os.environ["GITHUB_REPOSITORY"]
    if os.environ["GITHUB_REF"] != "refs/heads/" + os.environ["CI_DEFAULT_BRANCH"]:
        raise ValueError("Maintenance requires the default branch")
    info = api(f"repos/{name}")
    if (info["full_name"].casefold() != name.casefold()
            or str(info["id"]) != os.environ["GITHUB_REPOSITORY_ID"]
            or info["default_branch"] != os.environ["CI_DEFAULT_BRANCH"]):
        raise ValueError("Repository or default branch changed")
    return name, info


def run_preview(days):
    name, info = repository()
    before = cutoff(days)
    pages = api(f"repos/{name}/actions/runs?per_page=100", paginate=True)
    rows = {
        item["id"]: {"id": item["id"], "workflow_id": item["workflow_id"], "attempt": item["run_attempt"],
                     "updated_at": item["updated_at"], "head_sha": item["head_sha"]}
        for page in pages for item in page["workflow_runs"]
        if item["status"] == "completed" and item["repository"]["id"] == info["id"]
        and str(item["id"]) != os.environ["GITHUB_RUN_ID"] and timestamp(item["updated_at"]) < before
    }
    OUT.mkdir(exist_ok=True)
    write_json(OUT / "run-preview.json", {"repository": name, "cutoff": before.isoformat(),
                                          "candidates": sorted(rows.values(), key=lambda row: row["id"])})
    summary(["## Completed-run retention preview", "", f"- Candidates observed: {len(rows)}.",
             "- This snapshot may become stale before any separate operator action."])


def release_preview(days, keep):
    name, _ = repository()
    before = cutoff(days)
    keep = int(keep)
    if not 1 <= keep <= 100:
        raise ValueError("Choose between 1 and 100 releases to retain")
    pages = api(f"repos/{name}/releases?per_page=100", paginate=True)
    owned = []
    for page in pages:
        for item in page:
            markers = MARKER.findall(item.get("body") or "")
            if len(markers) != 1 or item["draft"] or item.get("immutable") is not False:
                continue
            run_id, attempt, commit = markers[0]
            if item["tag_name"] == f"android-ci-debug-{run_id}-{attempt}" and item["author"]["type"] == "Bot":
                if item["published_at"]:
                    owned.append((item, commit))
    owned.sort(key=lambda item: timestamp(item[0]["published_at"]), reverse=True)
    candidates = []
    for item, commit in owned[keep:]:
        if timestamp(item["published_at"]) >= before or timestamp(item["updated_at"]) >= before:
            continue
        tag = api(f"repos/{name}/git/ref/tags/{item['tag_name']}")
        if tag["object"]["type"] != "commit" or tag["object"]["sha"] != commit:
            continue
        candidates.append({"release_id": item["id"], "tag": item["tag_name"], "commit": commit,
                           "updated_at": item["updated_at"], "asset_ids": [asset["id"] for asset in item["assets"]]})
    OUT.mkdir(exist_ok=True)
    write_json(OUT / "release-preview.json", {"repository": name, "candidates": candidates,
                                              "cutoff": before.isoformat(), "keep": keep})
    summary(["## Debug Release retention preview", "", f"- Marker-owned candidates: {len(candidates)}.",
             "- Drafts, immutable releases and tags with uncertain ownership are excluded."])


def history():
    if run(["git", "rev-parse", "--is-shallow-repository"], capture_output=True).stdout.strip() != "false":
        raise ValueError("Full available history is required")
    with verified_tool("gitleaks") as executable:
        directory = executable.parent
        findings = directory / "findings.json"
        with (directory / "scan.log").open("wb") as stream:
            result = subprocess.run(
                [str(executable), "git", str(ROOT), "--log-opts=--all", "--redact=100",
                 "--report-format=json", "--report-path", str(findings), "--no-banner"],
                cwd=directory, stdout=stream, stderr=stream, timeout=600,
            )
        rows = read_json(findings)
        if result.returncode not in (0, 1) or not isinstance(rows, list) or bool(rows) != (result.returncode == 1):
            raise ValueError("History scan was incomplete")
        summary(["## Git history secret scan", "", f"- Findings requiring private review: {len(rows)}.",
                 "- Scope is objects reachable from the fetched refs. Raw findings and logs were ephemeral."])
        return int(bool(rows))


def updates():
    owner = TOOLS["actionlint"][0]
    current = read_json(ROOT / ".github/ci-tools.json")["actionlint"]["version"]
    upstream = api(f"repos/{owner}/releases/latest")
    candidate = upstream["tag_name"].removeprefix("v")
    if not VERSION.fullmatch(candidate) or upstream["draft"] or upstream["prerelease"]:
        raise ValueError("Upstream latest release is not a supported stable version")
    newer = tuple(map(int, candidate.split("."))) > tuple(map(int, current.split(".")))
    summary(["## Actionlint pin review", "",
             f"- Current: {current}. Upstream stable: {candidate}. Newer candidate: {newer}.",
             f"- [Upstream release](https://github.com/{owner}/releases/tag/v{candidate}).",
             "- Verify upstream review notes and the exact asset checksum before editing the pin."])


if __name__ == "__main__":
    try:
        operation, *values = sys.argv[1:]
        hosted()
        if operation == "actionlint":
            with verified_tool(operation) as executable:
                sys.exit(subprocess.run([str(executable), "-color"], cwd=ROOT, timeout=120).returncode)
        if operation == "history":
            sys.exit(history())
        if operation == "runs":
            run_preview(*values)
        elif operation == "releases":
            release_preview(*values)
        elif operation == "updates":
            updates()
        else:
            raise ValueError("Unknown maintenance operation")
    except (OSError, ValueError, KeyError, TypeError, tarfile.TarError, subprocess.SubprocessError):
        sys.exit("Validation or preview incomplete. Check selected scope, reviewed pins and API availability.")
