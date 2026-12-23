---
title: ShiftReport - Git Workflow (Local Reference)
---

# ShiftReport - Git Workflow (Local Reference)

[Project index](../README.md) · [General Git guides](../../Git/README.md)

Retained from the incoming local Git guide during the 26 October 2026 editorial pass. This is local operational context, not a verified status report or authorization to publish, build, inspect migrations/tests, or change a different repository. Commit IDs, branch state, file lists, verification claims, signing status, and pending work below are historical observations that must be checked against the actual project before use.

The source's ignore examples name `GITHUB-GUIDE.local.md`; that spelling differs from `github-guide.local.md` in this library. Case and path matter. Keeping a note here does not establish that any repository ignores it. Preserve its local/private handling when sharing or importing the library.

For routine procedures, use the shared Git guides. The project-specific section below is preserved for its unique context.


This section is intentionally project-specific. The preceding manual remains reusable for other repositories.

### Identity

```text
Repository: https://github.com/Hjjar-AI/ShiftReport.git
Remote: origin
Primary branch: Main
Root commit: 65eee0e Initial commit
```

At the time this guide was updated, local `Main` and the local `origin/Main` tracking ref both pointed to `65eee0e`. A tracking ref can be stale; fetch before relying on it.

The previous full-history replacement is complete. Do not force-push routine changes. The next publication should be a normal commit and normal push after checking the actual remote.

### Files expected in the current change

The deletion of `Plan.md` is intentional. Work tracking now uses:

```text
workDone.md
workRemains.md
```

Project documentation also includes:

```text
README.md
AGENTS.md
currentState.md
```

The application changes include hospital-agnostic setup, demo mode, encrypted join provisioning, report/PDF improvements, drawer/FAB improvements, readiness reporting, stale-write checks, and live admin authorization. Review the real staged diff rather than relying solely on this list.

### Private/ignored local files

These must remain ignored and local:

```text
local.properties
*.local.properties
legacy-hardcoded-credentials.local.properties
GITHUB-GUIDE.local.md
keys/
keystore.properties
*.jks
*.keystore
*.p12
*.pfx
*.pem
*.key
*.srjoin
*.rpb
*.rushdbackup
*.rushdbak
*.apk
*.aab
*.apks
```

Verify key rules:

```bash
git check-ignore -v local.properties
git check-ignore -v legacy-hardcoded-credentials.local.properties
git check-ignore -v GITHUB-GUIDE.local.md
git check-ignore -v keys
```

Do not use `git add -f` on these paths.

### Current publication procedure

1. Inspect without changing the index:

```bash
git status --short --branch
git diff --stat
git diff --check
git diff
```

2. Confirm remote state:

```bash
git fetch origin
git log --left-right --oneline Main...origin/Main
```

3. Stage and review every tracked change:

```bash
git add -A
git status --short
git diff --cached --stat
git diff --cached --check
git diff --cached
```

Confirm there are no tokens, credentials, signing files, real clinical records, exported reports, databases, backups, APKs, or AABs.

4. Commit:

```bash
git commit -m "Improve setup, report workflow, and concurrency safety"
git show --stat --oneline HEAD
git show --check HEAD
```

5. Fetch again and push normally:

```bash
git fetch origin
git log --left-right --oneline Main...origin/Main
git push origin Main
```

If remote-only commits appear with `>`, inspect and integrate them. Do not overwrite them with force.

6. Verify:

```bash
git fetch origin
git rev-parse Main
git rev-parse origin/Main
git status --short --branch
git log --oneline --decorate --graph -8
```

### Authentication

HTTPS remote:

```bash
git remote -v
```

Use a GitHub personal access token through a credential manager, never in the URL or command. SSH alternative:

```bash
git remote set-url origin git@github.com:Hjjar-AI/ShiftReport.git
ssh -T git@github.com
```

### Project verification rules

- Follow `AGENTS.md`.
- Always run `git diff --check` after edits.
- Do not inspect or change migration files unless explicitly requested.
- Do not inspect test-suite files unless explicitly requested.
- Do not run Gradle/build tasks unless explicitly authorized.
- Do not change Gradle/toolchain versions unless explicitly requested.
- Preserve the existing logo and About/credits page.

### Release privacy and signing checklist

- The current release build references debug signing; configure protected production signing before real distribution.
- Keep keys and passwords outside the repository.
- Confirm demo data is synthetic and in memory only.
- Confirm no hospital token, chat ID, real patient data, report, backup, or provisioning bundle is tracked.
- Build from the intended commit and record `git rev-parse HEAD`.
- Publish APK/AAB through a release/artifact channel, not Git history.

### If a credential is exposed

For a Telegram bot token, revoke/rotate through BotFather immediately. For other credentials, revoke them at their issuer. Then remove the value from the current tree, inspect all refs and GitHub surfaces, and decide whether `git filter-repo` plus a coordinated lease-protected rewrite is required.

The ignored file `legacy-hardcoded-credentials.local.properties` is for private reuse only. Its presence on disk is not permission to stage, print, share, or upload it.

### Force-push policy for ShiftReport

The initial-history rewrite has already been completed. Normal development uses:

```bash
git push origin Main
```

Only perform another rewrite after a separate explicit decision, verified backup, current remote fetch, recorded remote SHA, and exact `--force-with-lease=Main:<EXPECTED-SHA>`. Never use plain `--force` as a routine fix.
