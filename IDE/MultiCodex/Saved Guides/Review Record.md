---
title: Two Codex Accounts - Review Record
---

# Two Codex Accounts - Review Record

Reviewed 23 October 2026.

The [Markdown guide](Two-Codex-Accounts-VS-Code-Ubuntu.md) and a standalone tutorial named `Codex_Accounts_Tutorial.py` were recorded as corrected and checked as setup instructions. The Python tutorial is absent from this notes folder; the historical checks below were not repeated during note organization. Successful authentication of two real accounts and persistence across VS Code restarts remain unverified.

## Information checked

- OpenAI documents `CODEX_HOME` for the IDE extension and its authentication/configuration state. `CODEX_SQLITE_HOME` is separate, and a `sqlite_home` configuration setting takes precedence. [Official environment variables](https://learn.chatgpt.com/docs/config-file/environment-variables), [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference).
- File-based credential storage uses `auth.json` under the selected home. Credentials are cached, but expiry/revocation or policy can require reauthentication. The example explicitly uses plaintext credential files; organization storage requirements still apply. [Official authentication documentation](https://learn.chatgpt.com/docs/auth).
- VS Code documents separate `--user-data-dir` values for isolated environments; `--extensions-dir` selects extension storage. A normal second window or named profile alone does not supply the Codex-home separation used here. [Official VS Code CLI documentation](https://code.visualstudio.com/docs/configure/command-line).
- Desktop-entry `Exec` syntax and `%F` argument passing were checked against the [Freedesktop specification](https://specifications.freedesktop.org/desktop-entry-spec/latest/exec-variables.html).

This recipe combines documented controls. It is not an officially documented Codex multi-account switching feature. Both environments have the same Linux user's filesystem access.

## Corrections made

- Removed the original author's username and project paths from both shareable artifacts; added per-user shortcut-command generation.
- Documented Python 3.11+, Tkinter, optional CustomTkinter, executable selection, plaintext-token storage, configuration precedence, and the manual acceptance requirement.
- Moved clipboard-helper work off the GUI thread and added a timeout. Clipboard transport through the operating system was not exercised; command-copy payloads were checked without touching the user's clipboard.
- Replaced launcher's blocking stderr pipe with temporary-file capture, and guarded duplicate pending launches for each account.
- Made the full-guide view use the same personalized embedded content as the step instructions.
- Handled invalid extension-package metadata and checked the applied executable consistently.

## Local checks completed

Environment: Ubuntu 26.04.1 LTS, Python 3.14.4. Installed VS Code metadata: 1.140.0; official Codex extension metadata: 26.930.51102. These versions were read, not changed. Other Ubuntu/Python/client versions were not exercised.

- Python AST parsed; all 14 Bash examples passed syntax checks; both JSON examples parsed.
- The embedded guide exactly matches the Markdown file.
- Both CustomTkinter and Tkinter rendered all 15 stages in separate GUI processes, with no Python callback errors.
- All 16 command/example copy payloads matched their displayed source in each renderer.
- Progress save/restore, invalid-progress recovery, executable-path customization, and the full-guide view worked against temporary fixtures.
- Read-only step checks were invoked; invalid package metadata was handled.
- A simulated launcher emitting 150 KB of stderr and exiting unsuccessfully reported failure without blocking the UI. Duplicate pending launches were guarded.
- A simulated clipboard helper exceeded its timeout while GUI callbacks continued.
- Isolated shell execution with a substitute for VS Code verified account-specific directories, file permissions, existing-config preservation, removal of inherited IPC/SQLite overrides, argument handling with spaces, and generated launcher paths. The substitute did not run VS Code or authenticate.

No real account was signed in, signed out, or changed. No build, compilation/packaging command, project test suite, migration, dependency installation, or version update was run.

## Before marking the workflow verified for the team

Complete section 11 of the guide on a representative workstation with two authorized accounts: confirm each identity/workspace, use both environments concurrently, close every window in both environments, and reopen using the named launchers. Record the Ubuntu, VS Code, and extension versions and the result. Confirm that the storage choice follows your team's policy.

Share the `.md` guide and `.py` tutorial. The existing `Codex Accounts Tutorial.desktop` shortcut contains this workstation's absolute path; recreate or adapt that shortcut on another machine. It is not a portable launcher. The Python app contains an embedded guide, so the `.py` file can be shared by itself.
