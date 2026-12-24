#!/usr/bin/env python3
"""Read-only inventory of a repository's git/GitHub setup.

Usage: python3 audit_repo.py <repo-root> [--max-large 10]

Prints a Markdown report of facts and heuristic warnings. It never executes
workflows, never touches the network and never modifies the repository.
Heuristics use plain text matching (no YAML parser), so treat each line as a
pointer to read the file, not as a verdict.
"""

import argparse
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

SKIP_DIRS = {'.git', 'node_modules', '.gradle', 'build', '.kotlin', '.venv', 'venv',
             '__pycache__', 'dist', 'target', '.idea'}

ECOSYSTEMS = {
    'package.json': 'npm',
    'requirements.txt': 'pip',
    'pyproject.toml': 'pip',
    'Pipfile': 'pip',
    'build.gradle': 'gradle',
    'build.gradle.kts': 'gradle',
    'settings.gradle': 'gradle',
    'settings.gradle.kts': 'gradle',
    'pom.xml': 'maven',
    'Cargo.toml': 'cargo',
    'go.mod': 'gomod',
    'Gemfile': 'bundler',
    'composer.json': 'composer',
    'Dockerfile': 'docker',
    'pubspec.yaml': 'pub',
    'Package.swift': 'swift',
    'mix.exs': 'mix',
}

SUSPICIOUS_NAMES = re.compile(
    r'(\.jks|\.keystore|\.p12|\.pfx|\.pem|\.key|\.p8|\.env(\..+)?|id_rsa|id_ed25519|'
    r'secrets?\.(json|ya?ml|properties)|service-account.*\.json)$', re.I)

INJECTION_EXPR = re.compile(
    r'\$\{\{\s*(github\.head_ref|github\.event\.(issue|pull_request|comment|review|'
    r'review_comment|discussion|head_commit|commits|pages|workflow_run)[\w.\[\]*]*'
    r'(title|body|message|name|label|ref|email|head_ref|branch)[\w.]*)\s*\}\}')

SHA = re.compile(r'[0-9a-f]{40}')


def walk(root):
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            yield Path(current) / name


def read(path):
    try:
        return path.read_text(encoding='utf-8', errors='replace')
    except OSError:
        return ''


def triggers(text):
    """Return the set of event names under the top-level `on:` key."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        match = re.match(r'''^(?:on|"on"|'on')\s*:\s*(.*)$''', line)
        if not match:
            continue
        inline = match.group(1).split('#')[0].strip()
        if inline:
            return set(re.findall(r'[a-z_]+', inline))
        found = set()
        base = None
        for follow in lines[index + 1:]:
            if follow.strip() == '' or follow.lstrip().startswith('#'):
                continue
            if not follow.startswith((' ', '\t')):
                break
            indent = len(follow) - len(follow.lstrip())
            if base is None:
                base = indent
            key = re.match(r'^\s+([a-z_]+)\s*:', follow)
            if key and indent == base:
                found.add(key.group(1))
        return found
    return set()


def audit_workflows(root, out):
    files = sorted(list((root / '.github/workflows').glob('*.y*ml')))
    actions = sorted((root / '.github/actions').glob('**/action.y*ml')) if (root / '.github/actions').is_dir() else []
    out.append('## Workflows\n')
    if not files:
        out.append('- [warn] No workflow files under `.github/workflows/`.\n')
        return
    out.append(f'{len(files)} workflow file(s), {len(actions)} local composite action(s).\n')
    out.append('| File | Triggers | Top-level permissions | concurrency | jobs / timeouts |')
    out.append('| --- | --- | --- | --- | --- |')
    warnings = []
    manual_only = []
    for path in files + actions:
        text = read(path)
        relative = path.relative_to(root).as_posix()
        is_workflow = path in files
        if is_workflow:
            events = triggers(text)
            has_perm = bool(re.search(r'^permissions\s*:', text, re.M))
            has_conc = bool(re.search(r'^concurrency\s*:', text, re.M))
            jobs = len(re.findall(r'^\s+runs-on\s*:', text, re.M))
            timeouts = len(re.findall(r'^\s+timeout-minutes\s*:', text, re.M))
            out.append(f'| `{relative}` | {", ".join(sorted(events)) or "?"} | '
                       f'{"yes" if has_perm else "**no**"} | {"yes" if has_conc else "no"} | '
                       f'{jobs} / {timeouts} |')
            if events == {'workflow_dispatch'}:
                manual_only.append(relative)
            if not has_perm:
                warnings.append(f'`{relative}`: no top-level `permissions:`; the token falls back to the repo default (often read/write).')
            if jobs > timeouts:
                warnings.append(f'`{relative}`: {jobs} job(s) with `runs-on` but {timeouts} `timeout-minutes` (default job timeout is 6 hours).')
            if 'pull_request_target' in events:
                warnings.append(f'`{relative}`: uses `pull_request_target`; it runs with base-repo secrets, so never check out or run PR-head code in it.')
            if 'workflow_run' in events:
                warnings.append(f'`{relative}`: uses `workflow_run`; verify it does not consume untrusted artifacts with privileged tokens.')
        for number, line in enumerate(text.splitlines(), 1):
            uses = re.search(r'^\s*-?\s*uses\s*:\s*([^\s#]+)', line)
            if uses:
                target = uses.group(1).strip('\'"')
                if target.startswith('./'):
                    continue
                if target.startswith('docker://'):
                    if '@sha256:' not in target:
                        warnings.append(f'`{relative}:{number}`: docker action not pinned by digest: `{target}`')
                    continue
                ref = target.split('@', 1)[1] if '@' in target else ''
                if not SHA.fullmatch(ref):
                    warnings.append(f'`{relative}:{number}`: `{target}` is not pinned to a full commit SHA.')
            if re.search(r'^\s*key\s*:.*github\.run_(id|number|attempt)', line):
                warnings.append(f'`{relative}:{number}`: cache key contains a per-run value, so every run writes a new entry.')
            if INJECTION_EXPR.search(line) and not re.match(r'^\s*[A-Za-z_][A-Za-z0-9_]*\s*:\s*[\'"]?\$\{\{', line):
                warnings.append(f'`{relative}:{number}`: untrusted-looking expression outside an `env:` assignment (possible script injection): `{line.strip()[:100]}`')
        if is_workflow:
            if 'persist-credentials' not in text and 'actions/checkout' in text:
                warnings.append(f'`{relative}`: `actions/checkout` without `persist-credentials: false`.')
            uploads = len(re.findall(r'uses\s*:\s*actions/upload-artifact', text))
            retention = len(re.findall(r'retention-days\s*:', text))
            if uploads > retention:
                warnings.append(f'`{relative}`: {uploads} artifact upload(s), {retention} `retention-days` (default retention is long; set it to save storage).')
    out.append('')
    if manual_only:
        out.append(f'- [warn] {len(manual_only)} workflow(s) are `workflow_dispatch` only: ' + ', '.join(f'`{m}`' for m in manual_only[:6]) + (' ...' if len(manual_only) > 6 else ''))
    if len(manual_only) == len(files):
        out.append('- [warn] **No workflow runs automatically** (no push, pull_request or schedule triggers).')
    for item in warnings:
        out.append(f'- [warn] {item}')
    if not warnings:
        out.append('- [info] No heuristic warnings.')
    out.append('')


def audit_repo_files(root, relatives, out):
    lower = {name.lower(): name for name in relatives}
    out.append('## Repository files\n')

    def has(*names):
        return [name for name in names if name.lower() in lower]

    checks = [
        ('LICENSE', has('LICENSE', 'LICENSE.md', 'LICENSE.txt', 'COPYING')),
        ('SECURITY.md', has('SECURITY.md', '.github/SECURITY.md')),
        ('CODEOWNERS', has('CODEOWNERS', '.github/CODEOWNERS', 'docs/CODEOWNERS')),
        ('CONTRIBUTING', has('CONTRIBUTING.md', '.github/CONTRIBUTING.md')),
        ('PR template', has('.github/pull_request_template.md', 'pull_request_template.md')),
        ('Issue config', has('.github/ISSUE_TEMPLATE/config.yml')),
        ('Release notes config', has('.github/release.yml')),
        ('.gitattributes', has('.gitattributes')),
        ('.editorconfig', has('.editorconfig')),
        ('Dependabot', has('.github/dependabot.yml', '.github/dependabot.yaml')),
    ]
    for label, found in checks:
        out.append(f'- [{"info" if found else "warn"}] {label}: {", ".join(f"`{f}`" for f in found) if found else "missing"}')
    issue_templates = [r for r in relatives if r.startswith('.github/ISSUE_TEMPLATE/')]
    out.append(f'- [info] Issue templates: {len(issue_templates)} file(s)')

    gitignore = read(root / '.gitignore')
    if gitignore:
        wanted = {
            '.env': r'^\.env', 'keystores': r'\.(jks|keystore)|\*\.p12|\*\.pem|\*\.key',
            'editor folders': r'\.idea|\.vscode', 'OS noise': r'DS_Store|Thumbs\.db',
            'build output': r'build/|dist/|target/|node_modules',
        }
        missing = [label for label, pattern in wanted.items() if not re.search(pattern, gitignore, re.M)]
        out.append(f'- [{"warn" if missing else "info"}] .gitignore coverage gaps: {", ".join(missing) if missing else "none obvious"}')
    else:
        out.append('- [warn] No `.gitignore`.')
    vscode_tracked = [r for r in relatives if r.startswith('.vscode/')]
    if vscode_tracked:
        out.append(f'- [info] Tracked `.vscode/` files: {", ".join(vscode_tracked)}')
    out.append('')


def audit_dependabot(root, relatives, out):
    out.append('## Dependency update coverage\n')
    detected = defaultdict(list)
    for relative in relatives:
        name = Path(relative).name
        if name in ECOSYSTEMS:
            detected[ECOSYSTEMS[name]].append(relative)
        elif name.startswith('requirements') and name.endswith('.txt'):
            detected['pip'].append(relative)
    if (root / '.github/workflows').is_dir():
        detected['github-actions'].append('.github/workflows')
    configured = set()
    for name in ('.github/dependabot.yml', '.github/dependabot.yaml'):
        configured |= set(re.findall(r'package-ecosystem\s*:\s*[\'"]?([\w-]+)', read(root / name)))
    if not detected:
        out.append('- [info] No known package manifests detected.\n')
        return
    for ecosystem, found in sorted(detected.items()):
        status = 'configured' if ecosystem in configured else '**not in Dependabot**'
        out.append(f'- [{"info" if ecosystem in configured else "warn"}] {ecosystem}: {status} (e.g. `{found[0]}`)')
    out.append('')


def audit_hooks_and_names(root, relatives, out):
    out.append('## Hooks, names and file hygiene\n')
    hooks = [r for r in relatives if r.startswith(('.githooks/', '.husky/'))
             and not r.startswith('.husky/_')]
    for hook in hooks:
        path = root / hook
        if path.is_file() and not os.access(path, os.X_OK):
            out.append(f'- [warn] Hook `{hook}` is not executable (git silently skips non-executable hooks).')
    if hooks:
        out.append(f'- [info] Hook files: {", ".join(f"`{h}`" for h in hooks)}. Hooks are opt-in per clone unless installed by a bootstrap step; CI must enforce the same checks.')
    elif (root / '.pre-commit-config.yaml').is_file():
        out.append('- [info] `.pre-commit-config.yaml` present.')
    else:
        out.append('- [info] No tracked hooks found.')
    buckets = defaultdict(list)
    for relative in relatives:
        buckets[relative.lower()].append(relative)
    for names in buckets.values():
        if len(names) > 1:
            out.append(f'- [warn] Case collision (breaks Windows/macOS default clones): {", ".join(f"`{n}`" for n in names)}')
    sizes = []
    suspicious = []
    for relative in relatives:
        path = root / relative
        try:
            size = path.stat().st_size
        except OSError:
            continue
        if size > 1_000_000:
            sizes.append((size, relative))
        if SUSPICIOUS_NAMES.search(Path(relative).name) and not relative.endswith(('.example', '.sample', '.template')):
            suspicious.append(relative)
    for size, relative in sorted(sizes, reverse=True)[:ARGS.max_large]:
        out.append(f'- [info] Large file: `{relative}` ({size / 1_000_000:.1f} MB)')
    for relative in suspicious:
        out.append(f'- [warn] Name suggests key/secret material is tracked: `{relative}`')
    out.append('')


def main():
    global ARGS
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('root')
    parser.add_argument('--max-large', type=int, default=10)
    ARGS = parser.parse_args()
    root = Path(ARGS.root).resolve()
    if not root.is_dir():
        sys.exit(f'Not a directory: {root}')
    relatives = sorted(p.relative_to(root).as_posix() for p in walk(root))
    out = [f'# Repository audit: `{root.name}`\n',
           f'{len(relatives)} files scanned (skipping VCS, dependency and build folders). '
           + ('A `.git` directory is present.' if (root / '.git').exists()
              else 'No `.git` directory: history, branches and remotes were not assessed.'), '']
    audit_workflows(root, out)
    audit_repo_files(root, relatives, out)
    audit_dependabot(root, relatives, out)
    audit_hooks_and_names(root, relatives, out)
    print('\n'.join(out))


if __name__ == '__main__':
    main()
