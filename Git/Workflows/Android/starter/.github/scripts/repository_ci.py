#!/usr/bin/env python3
"""Lightweight tracked-source, credential-pattern and workflow pin checks."""

import ast
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

from android_ci import ROOT, check_wrapper, relative, validate_config

SKIP = {"test", "tests", "androidTest", "testFixtures", ".gradle", ".kotlin", "build", "node_modules"}
PRIVATE = {".jks", ".keystore", ".p12", ".pfx", ".pem", ".key", ".apk", ".aab", ".idsig", ".db"}
PRIVATE_DIRS = {"ci-evidence", ".signing"}
TEXT = {".py", ".md", ".json", ".xml", ".yml", ".yaml", ".kt", ".kts", ".java", ".groovy", ".gradle",
        ".txt", ".sh", ".properties", ".toml", ".bat"}
SECRET_RULES = {
    "private key header": re.compile(r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----"),
    "GitHub token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,255}|github_pat_[A-Za-z0-9_]{50,255})\b"),
    "AWS access key format": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
}
USE = re.compile(r"^\s*(?:-\s*)?uses:\s*['\"]?([^'\"#\s]+)", re.M)
PIN = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_./-]+)?@[a-f0-9]{40}")


def check_actions(path, text, tracked):
    for action in USE.findall(text):
        if action.startswith("./"):
            destination = relative(action.removeprefix("./"))
            candidates = [destination / "action.yml", destination / "action.yaml"]
            if destination.suffix in (".yml", ".yaml") and destination.parent == ROOT / ".github/workflows":
                candidates.append(destination)
            if not any(candidate in tracked for candidate in candidates):
                yield f"{path.relative_to(ROOT)}: missing tracked local action or workflow {action}"
        elif not PIN.fullmatch(action):
            yield f"{path.relative_to(ROOT)}: action requires a full commit pin"


def check_links(path, text):
    prose = re.sub(r"(?ms)^(\x60{3}|~~~).*?^\1[^\n]*$", "", text)
    for match in re.findall(r"\]\((<[^>]+>|[^)\s]+)\)", prose):
        url = urlsplit(match.strip("<>"))
        if not url.path or url.scheme or url.netloc or url.path.startswith("/"):
            continue
        target = (path.parent / unquote(url.path)).resolve()
        if target.is_relative_to(ROOT) and not target.exists():
            yield f"{path.relative_to(ROOT)}: missing local link {url.path}"


def main():
    config = validate_config(require_configured=False)
    check_wrapper(relative(config["gradle_root"]))
    raw = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    paths = [Path(name) for name in raw.decode().split("\0") if name]
    tracked = {ROOT / path for path in paths}
    problems, count = [], 0
    for name in paths:
        path = ROOT / name
        if name.suffix.lower() in PRIVATE or set(name.parts) & PRIVATE_DIRS or (
                name.name.startswith(".env") and name.name != ".env.example"):
            problems.append(f"{name}: private or generated file tracked")
            continue
        if set(name.parts) & SKIP or path.suffix not in TEXT:
            continue
        if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
            problems.append(f"{name}: source symlink requires review")
            continue
        count += 1
        try:
            text = path.read_text(encoding="utf-8")
            for rule, pattern in SECRET_RULES.items():
                for finding in pattern.finditer(text):
                    line = text.count("\n", 0, finding.start()) + 1
                    problems.append(f"{name}:{line}: possible {rule}. Value withheld.")
            if path.suffix == ".py":
                ast.parse(text, filename=str(name))
            elif path.suffix == ".json":
                json.loads(text)
            elif path.suffix == ".xml":
                ET.fromstring(text)
            elif path.suffix == ".md":
                problems.extend(check_links(path, text))
            if name.parts[:2] in ((".github", "workflows"), (".github", "actions")) and path.suffix in (".yml", ".yaml"):
                problems.extend(check_actions(path, text, tracked))
        except (OSError, ValueError, ET.ParseError, SyntaxError):
            problems.append(f"{name}: unreadable or invalid source")
    print(f"Tracked-source review: {count} text files, {len(problems)} findings.")
    for problem in problems:
        print(problem)
    return int(bool(problems))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError):
        sys.exit("Repository review incomplete. Check configuration, wrapper and tracked paths.")
