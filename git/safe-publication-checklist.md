# Checklist: publish a repository change safely

For a repository that sits next to private files, signing keys and real data. Replace `main` with your primary branch (e.g., `Main`, used in ShiftReport).

[Git](README.md) · [Daily work](daily-work-and-recovery.md)

## Keep private files out

Typical ignore entries:

```text
local.properties
*.local.properties
*.local.md
keys/
keystore.properties
*.jks
*.keystore
*.p12
*.pfx
*.pem
*.key
*.apk
*.aab
*.apks
```

Add the app's own connection and backup extensions (e.g., `*.srjoin`, `*.rpb` in ShiftReport). Verify with `git check-ignore -v <path>`; the name is case-sensitive. Never `git add -f` these. An ignored file is still not permission to print, share or upload it.

## Publish

```bash
git status --short --branch
git diff --stat
git diff --check
git diff
git fetch origin
git log --left-right --oneline main...origin/main
```

Review the real diff, not a remembered list of changes. Then:

```bash
git add -A
git diff --cached --stat
git diff --cached --check
git diff --cached
```

Confirm there are no tokens, credentials, signing files, real records, exported reports, databases, backups or packages. Commit, fetch again, and push normally. Lines marked `>` in the left-right log are remote commits to integrate, not overwrite. Afterwards compare `git rev-parse main` with `git rev-parse origin/main`.

## Credentials and history

- Authenticate through a credential manager or SSH, never with a token in a URL or command.
- If a credential leaks, revoke it at the issuer first (BotFather for a Telegram bot token). Then remove it from the tree and check [history cleanup](history-rewrites-and-secret-cleanup.md).
- Force-push only after a separate decision, a verified backup and a fresh fetch, using `--force-with-lease=main:<EXPECTED-SHA>`, never plain `--force`.

## Before a release

- Release builds do not use debug signing, and keys and passwords live outside the repository.
- Demo data is synthetic.
- Record the source commit, and publish packages as release artifacts, not in Git.

*Generalized from a project's local Git guide (ShiftReport); not re-run.*
