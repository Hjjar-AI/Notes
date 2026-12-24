---
title: Multiple Linux Accounts - Tools, Caches, and Credentials
---

# Multiple Linux Accounts - Tools, Caches, and Credentials

[Systems index](../README.md) · [Gradle account guide](../../android/build-and-toolchains/android-toolchains-shared-sdks-and-gradle-caches.md#source-gradle-caches-across-linux-accounts)

Two Linux users, two application logins, two VS Code processes/profiles, two Git identities and two Android signing keys are different boundaries. Plan each intentionally instead of treating “two accounts” as one setting.

## Separate shared and private state

| State | Decision |
| --- | --- |
| Maintained executables/SDKs | Shared readable/executable installations can avoid duplicates |
| Mutable caches, daemon registries and output | Keep per-account; also separate parallel checkouts |
| Source tree | Share only reviewed paths if appropriate, or use separate clones |
| Git metadata | Source-folder access does not imply authority/writability of root `.git` |
| Credentials, tokens and private home settings | Owned by the intended user; no blanket sharing |
| Debug signing certificate | Explicitly select the same key when debug APKs must update one installation |
| Production signing | Separate protected identity and recovery policy |

A sandbox showing `nobody:nogroup` may reflect a mapped view rather than host corruption. Verify actual identity/ownership, groups, ACLs and failing path before proposing permission repairs. Do not “fix” another user's protected daemon directory merely because a shared parent is writable.

Read-only inspection examples:

```bash
id
getent group developer
namei -l /path/to/shared/project
getfacl -cp /path/to/shared/project
```

Check from each user's real login session. Directory traversal matters at every parent. An administrator can authorize a narrowly scoped group/ACL change, but the scope can expose deployment configuration or signing material. Do not recurse over homes, all `/opt`, or a project root when only one reviewed subtree is meant to be shared. New group membership and inherited permissions need fresh-session/new-file checks.

## Configure each account from its own session

Prefer a user-run helper or explicit authenticated account session for private shell settings. Do not bypass home isolation, request passwords in chat, or infer private configuration from another user's output. Normal builds should run as the intended user, not root.

Before editing `.bashrc`, preserve a private timestamped backup. Inspect executable assignments and order: a later `GRADLE_USER_HOME` can intentionally override an earlier legacy block. Reorganizing comments/sections must preserve executable order and behavior unless changing that behavior is requested. Managed begin/end markers make repeatable updates easier; do not duplicate blocks on each run.

Use syntax-only `bash -n` for shell editing when appropriate; do not source startup files simply to verify formatting, because they can execute arbitrary startup commands. A syntax pass does not prove the correct environment is inherited by an existing terminal or IDE.

Command-scoped environment variables can select an installed tool/cache without changing global PATH, Java or SDK defaults. A desktop-launched IDE may inherit a different environment from a terminal. Restart the relevant process after deliberate changes and inspect its actual selections.

## Shared source is not shared Git authority

A group-writable Android subfolder can coexist with owner-only backend/root/Git metadata. A second account can build the authorized Android tree while logging in its own writable home; it may still be unable to commit from the root repository. Choose an independently writable clone or use the repository owner's authorized workflow. Do not grant Git mutation rights indirectly by broad permission repair.

Avoid simultaneous builds of the same checkout. Even with per-user dependency caches, generated output, configuration cache, tracked version counters or exports can collide. Preserve checkout-specific namespaces and the source launcher's real override rules.

## Android and application account details

Use [read-only dependency snapshots](../../android/build-and-toolchains/android-toolchains-shared-sdks-and-gradle-caches.md#source-gradle-caches-across-linux-accounts), [shared debug signing](../../android/signing-and-release/shared-debug-signing-across-accounts.md), and the [build wrapper controls](../../android/build-and-toolchains/project-build-wrapper-controls.md) for the Android-specific controls. A permission check or matching key fingerprint is not a verified second-account build/update.

For two Codex logins under **one Linux user**, use the separate [existing Codex/VS Code guide](../../ide/multicodex/manual-setup.md) and its review limits. That topic concerns separate application state, not creating OS users or sharing Android caches. This extraction did not sign in, change credentials, launch an IDE, edit either user's home, or repeat that tutorial's runtime checks.

Source trail: Lects' Android guide and multi-account/Bash-organization records, Mukhtabir/ShiftReport cache and signing guides; [coverage map](../../library/guide-sources-and-checks.md#historical-project-extraction).
