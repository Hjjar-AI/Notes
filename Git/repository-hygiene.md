# Tracked files, ignore rules, and repository cleanup

## Pattern rules

Patterns in a `.gitignore` are relative to the directory containing that file. A root `.gitignore` applies down the repository tree; nested files can refine the rules for their subdirectories.

| Pattern | Meaning in a root `.gitignore` |
| --- | --- |
| `node_modules/` | Directories with this name at any depth |
| `/dist/` | Only the root build-output directory |
| `*.log` | Matching filenames at any depth |
| `docs/*.html` | HTML files directly inside `docs` |
| `docs/**/*.html` | HTML files inside `docs`, including subdirectories |
| `!important.log` | Re-include the path, unless an enclosing directory is excluded |

A slash in the middle anchors a pattern relative to that `.gitignore`. `$` is literal, not a regular-expression end marker. To include a file inside an excluded directory, its parent directories must also be traversable; simply negating the filename is insufficient.

Use `.git/info/exclude` for local repository-only rules and `core.excludesFile` for personal global rules. Neither replaces shared `.gitignore` rules.

## Compact starting template

Adapt this to the actual project; keep patterns that apply:

```gitignore
# Local credentials; the example must contain placeholders only
.env
.env.*
!.env.example

# JavaScript dependencies and generated output
node_modules/
/dist/
/.next/
/.vite/

# Python bytecode, environments, and generated distributions
__pycache__/
*.py[cod]
.venv/
venv/
/build/
*.egg-info/

# Logs and OS metadata
*.log
.DS_Store
Thumbs.db

# Personal editor state; allow intentionally shared settings
.idea/
.vscode/*
!.vscode/extensions.json
```

Do not ignore all `scripts/` by default. Do not assume every `.db` file is disposable. Dependency lockfiles belong in application repositories; excluding dependencies does not mean excluding their manifests or locks.

## Stack-specific additions

For Python, keep the dependency manifest and the project's chosen lock/requirements files; ignore local environments and generated caches. For frontend applications, keep the lockfile for the chosen package manager and document supported runtimes. Avoid copying a list of tool names as mandatory project policy.

For Android projects, add rules appropriate to their actual layout:

```gitignore
.gradle/
.kotlin/
**/build/
local.properties
*.local.properties
keystore.properties
*.jks
*.keystore
*.apk
*.aab
*.apks
```

Keep wrapper files and version catalogs needed to reproduce the project. Signing keys, passwords, and provisioning credentials need protected storage. Ignore their exact paths; broad certificate patterns can also hide intentionally public certificates. Do not publish real patient/customer records, exports, local databases, or backups. Use synthetic examples where data samples are needed. Document required SDK/JDK expectations without changing them during repository cleanup.

## Find out which rule applies

Start with the actual path, including its case. A tracked file remains in the index even when an ignore rule would otherwise match it.

```sh
git status --short --ignored -- path/to/file
git ls-files --stage -- path/to/file
git check-ignore -v --no-index -- path/to/file
```

For the whole checkout use `git status --short --ignored`. Ordinary `git check-ignore -v -- path/to/file` suppresses tracked paths. `git ls-files --stage` shows the index entry, including its executable mode. `git check-ignore --no-index` evaluates ignore rules even for tracked paths, and `-v` identifies the controlling rule when reported. A rule beginning with `!` re-includes a path when its parent directories allow it.

| Where to put a rule | Applies to |
| --- | --- |
| Tracked `.gitignore` | Shared generated paths and repository conventions |
| `info/exclude` | Local-only ignores for this repository |
| Git's user excludes file | Workstation-wide editor or operating-system files |

Use `git rev-parse --git-path info/exclude` to locate the repository-local file. `git config --show-origin --get core.excludesFile` shows an explicit user excludes override when one is configured.

If an ordinary generated file became tracked, review its use in clean checkouts. To stage dropping that one file from Git while keeping its local copy, use `git rm --cached -- path/to/file` and add the appropriate ignore rule. Review the staged deletion and tell collaborators if they need to retain copies before updating. If a credential was exposed, revoke or rotate it and follow the repository's incident procedure. [Recovery and credentials](daily-work-and-recovery.md#recover-intentionally)

Use `git rm -r --cached -- path/to/selected-directory` only when an entire reviewed directory needs to leave the index. Stage the ignore change with the deletion and verify the staged paths. Earlier copies remain in history. Use the [credential incident guide](history-rewrites-and-secret-cleanup.md#credential-incident) for exposed credentials.

## Diagnose line endings and executable mode

```sh
git check-attr text eol -- path/to/file
git ls-files --eol -- path/to/file
git ls-files --stage -- path/to/file
git diff --summary -- path/to/file
```

For example, use a shared `.gitattributes` baseline and adapt binary rules to the project.

```gitattributes
* text=auto
*.sh text eol=lf
*.bat text eol=crlf
*.png binary
*.jpg binary
*.pdf binary
```

Review existing `core.autocrlf` before changing global settings. Git's EOL report shows the index state, working-tree state and applicable attributes. Keep portable text and binary rules in `.gitattributes`. After an intentional attribute change on an already tracked path, use `git add --renormalize -- path/to/file` and review the staged diff. Keep a deliberate renormalization separate from behavioral edits.

Index modes `100644` and `100755` distinguish ordinary and executable files. When a portable script must be executable, confirm the tracked mode and review the mode change before committing. Use the actual project guidance for wrapper scripts and platform-specific files.

## Preview cleanup inside an owned output directory

```sh
git clean -nd -- build-output/
git clean -ndX -- build-output/
```

The first preview lists untracked, non-ignored candidates. The second lists ignored candidates. Use a literal output path you have checked. Keep credentials, unique downloads, evidence and reusable caches outside cleanup of disposable outputs. Review the preview and apply only the explicitly selected removals. Lowercase `-x` expands selection to both ignored and ordinary untracked files. Git generally cannot recover deleted untracked files.

Use `git ls-tree -r -l HEAD` when large committed files are the concern. The listing includes sizes for blobs in the current committed tree. Older reachable commits, tags and Git hosting artifacts have separate lifecycles, so inspect the relevant source before deciding where to reclaim space.

## Review hooks and shared checks

Inspect an effective `core.hooksPath` with `git config --show-origin --get core.hooksPath`. With no override, use `git rev-parse --git-path hooks` to locate Git's default hook directory. Review the scripts before enabling a hook. Local hooks provide feedback in the checkout. Use CI checks or repository controls for requirements that need shared enforcement. [Repository controls and CI provenance](github-repository-and-ci.md#put-each-control-where-it-takes-effect) · [Git and GitHub index](README.md)

## Inspect repository storage and health

Use `git count-objects -vH` to inspect object storage and `git fsck` to check integrity. Dangling commits can hold recoverable work. Let routine Git maintenance preserve its normal recovery windows. Treat history-size remediation as a separate effort with original refs and rehearsed recovery. Anchor a root-local exclude as `/local/` if source packages elsewhere are also named `local`.

## References

[gitignore](https://git-scm.com/docs/gitignore), [git-check-ignore](https://git-scm.com/docs/git-check-ignore), [gitattributes](https://git-scm.com/docs/gitattributes).
