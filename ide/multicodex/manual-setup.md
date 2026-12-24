---
title: Two-Codex-Accounts-VS-Code-Ubuntu
---

# Two-Codex-Accounts-VS-Code-Ubuntu

Reviewed: 23 October 2026

This guide covers **two OpenAI Codex accounts** in the official Codex extension for VS Code. It gives you two launchers—**Codex Personal** and **Codex Work**—that can stay open and signed in at the same time.

You sign in once per account during setup. Afterward, open the appropriate launcher instead of signing out and back in. An expired/revoked session or organization policy can still require authentication again.

No account-switching extension, second Linux user, second VS Code installation, or `sudo` is needed. The only extension required is the official OpenAI Codex extension.

**Review status:** the official references and account-isolation controls were rechecked. The tutorial GUI, command-copy payloads, progress storage, and generated setup files have been checked locally. A successful two-account browser login and persistence across VS Code restarts still require the manual acceptance checks in section 11. This is a setup guide, not a production deployment certification.

**Scope:** local, installed VS Code on Ubuntu under one Linux user. Follow your team's approved account/workspace and credential-storage policies. This guide does not configure remote extension hosts or bypass organization controls.

## 1. What makes this work

Each launcher uses its own Codex home and VS Code user-data directory. `CODEX_HOME` is supported by the IDE extension and selects its config, authentication, and local state. [OpenAI environment-variable documentation](https://learn.chatgpt.com/docs/config-file/environment-variables).

VS Code documents `--user-data-dir` as the way to isolate instances and their environments. We also assign a dedicated extension directory. This recipe combines those documented controls; it is not a built-in Codex multi-account switcher. [VS Code command-line documentation](https://code.visualstudio.com/docs/configure/command-line#isolating-vs-code-instances).

| Item | Personal launcher | Work launcher |
| --- | --- | --- |
| Ubuntu user | Your current user | Your current user |
| VS Code executable | `/usr/bin/code` | `/usr/bin/code` |
| Codex state | `~/.local/share/codex-vscode/personal/codex` | `~/.local/share/codex-vscode/work/codex` |
| VS Code user data | `~/.local/share/codex-vscode/personal/vscode` | `~/.local/share/codex-vscode/work/vscode` |
| Extensions | `~/.local/share/codex-vscode/personal/extensions` | `~/.local/share/codex-vscode/work/extensions` |
| ChatGPT account | Your first account | Your second account |

Names such as `personal` and `work` are local labels. They do not create accounts or change account subscriptions.

These directories separate application state within your Ubuntu user. They do not isolate access to project files: both windows still have your normal filesystem permissions.

### Why two ordinary windows or named profiles are insufficient

A second ordinary window can inherit the first instance's environment. A named VS Code profile alone also does not establish a separate Codex home. Use both isolation controls above. `--new-window` by itself is insufficient. [VS Code instance isolation](https://code.visualstudio.com/docs/configure/command-line#isolating-vs-code-instances).

## 2. Before starting

You need:

- VS Code installed locally on Ubuntu.
- Two accounts that can use Codex.
- A browser for the initial authentication.
- The official Codex extension in each of the two isolated instances.

Find the executable on each team member's machine:

```bash
command -v code
```

The wrapper below uses `/usr/bin/code`. If your command returns another path, replace that one executable path in the wrapper. A Snap installation might use `/snap/bin/code`.

The commands use Bash. Run setup in Ubuntu Terminal. Keep using your ordinary Linux user.

The optional interactive Python tutorial requires **Python 3.11 or newer and Tkinter**. It uses CustomTkinter when available and otherwise falls back to Tkinter. Python requirements apply to the tutorial app, not to the shell setup in this guide. To start the app from its folder:

```bash
python3 Codex_Accounts_Tutorial.py
```

Use a Python interpreter with Tkinter installed. If your Ubuntu default Python is older than 3.11, use a suitable existing interpreter or follow this Markdown guide directly.

Before signing in, check for intentional authentication/provider settings in your environment and approved team configuration. This recipe selects a Codex home; it does not remove API keys, workload identities, or organization policy. Review those locally without printing secrets.

## 3. Create two separate storage areas

This recipe explicitly chooses file-based Codex credentials. OpenAI documents that `cli_auth_credentials_store = "file"` stores authentication under the selected `CODEX_HOME`. These plaintext token files rely on filesystem permissions for protection. Keep them private. Organization-enforced storage requirements take precedence. [OpenAI authentication documentation](https://learn.chatgpt.com/docs/auth#credential-storage).

Copy this block into Terminal:

```bash
(
  set -eu
  umask 077
  mkdir -p "$HOME/.local/bin"

  for account in personal work; do
    account_root="$HOME/.local/share/codex-vscode/$account"
    mkdir -p "$account_root/codex" "$account_root/vscode" "$account_root/extensions"
    chmod 700 "$account_root" "$account_root/codex" "$account_root/vscode" "$account_root/extensions"

    if [ ! -e "$account_root/codex/config.toml" ]; then
      printf '%s\n' 'cli_auth_credentials_store = "file"' > "$account_root/codex/config.toml"
      chmod 600 "$account_root/codex/config.toml"
    else
      printf 'Kept existing config: %s\n' "$account_root/codex/config.toml"
    fi
  done
)
```

Existing config files are retained. If these directories already existed, check each `config.toml` locally and ensure the intended storage setting is present once, at the top level before any `[table]` section. Never paste an authentication file into chat.

This setup leaves your default `~/.codex` directory in place. Each new Codex home starts with its own configuration and history. Review and selectively recreate your approved settings, rules, and skills before using either environment for work; avoid copying an entire old Codex home or linking authentication between accounts. Keep any `sqlite_home` override separate as well: that config setting takes precedence over `CODEX_SQLITE_HOME`. [OpenAI configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference).

## 4. Create one launcher script

This block creates `~/.local/bin/code-codex`. If you already have a custom script at that exact path, save it elsewhere before running the block.

```bash
cat > "$HOME/.local/bin/code-codex" <<'SCRIPT'
#!/usr/bin/env bash
set -euo pipefail

account="${1:-}"
case "$account" in
  personal|work) shift ;;
  *)
    printf 'Usage: %s personal|work [folder or file ...]\n' "$0" >&2
    exit 2
    ;;
esac

account_root="$HOME/.local/share/codex-vscode/$account"
if [ ! -f "$account_root/codex/config.toml" ]; then
  printf 'Complete the storage setup first: %s\n' "$account_root/codex/config.toml" >&2
  exit 1
fi

umask 077
exec env -u VSCODE_IPC_HOOK_CLI -u CODEX_SQLITE_HOME \
  CODEX_HOME="$account_root/codex" \
  /usr/bin/code \
  --user-data-dir "$account_root/vscode" \
  --extensions-dir "$account_root/extensions" \
  --new-window \
  "$@"
SCRIPT

chmod 700 "$HOME/.local/bin/code-codex"
```

The script selects the account's directories and passes project paths without losing spaces. It removes the integrated terminal's VS Code routing hook and an inherited Codex SQLite-location override for this launch. The latter avoids directing both accounts to the same inherited database location. `CODEX_SQLITE_HOME` is documented separately from `CODEX_HOME`. [OpenAI environment-variable documentation](https://learn.chatgpt.com/docs/config-file/environment-variables).

You do not need to add anything to `.bashrc` or globally export `CODEX_HOME`.

## 5. Open Personal and sign in once

Run:

```bash
"$HOME/.local/bin/code-codex" personal
```

In the new window:

1. Open Extensions with **Ctrl+Shift+X**.
2. Find **Codex – OpenAI's coding agent**, published by **OpenAI**. Its extension ID is `openai.chatgpt`.
3. Install or enable the official extension.
4. Open the Codex sidebar.
5. Choose **Sign in with ChatGPT**, and authenticate your first account.
6. Check the account shown in Codex before starting work.

The official extension and sidebar workflow are described in the [OpenAI IDE guide](https://learn.chatgpt.com/docs/codex/ide).

This is a fresh VS Code environment, so missing extensions or unfamiliar settings are expected.

## 6. Open Work and sign in once

Finish the first login flow before starting the second. Then run:

```bash
"$HOME/.local/bin/code-codex" work
```

Install the same official Codex extension in this window and authenticate your second account.

If the browser automatically selects the first account, open the second login URL in a separate browser profile or private window and authenticate the second account there. Keep the original URL intact. You can keep two browser profiles signed in as well; no browser account-switching extension is needed.

After setup, use the launchers to select the account. Cached credentials are reused; normal daily use does not require signing out. [OpenAI login-caching documentation](https://learn.chatgpt.com/docs/auth#login-caching).

## 7. Make the windows visibly different

In each isolated window, press **Ctrl+Shift+P** and choose **Preferences: Open User Settings (JSON)**. Merge the following into the existing JSON object instead of replacing unrelated settings.

Personal:

```json
{
  "window.title": "[Codex PERSONAL] ${rootName}${separator}${activeEditorShort}",
  "workbench.colorCustomizations": {
    "titleBar.activeBackground": "#164E63",
    "titleBar.activeForeground": "#FFFFFF"
  }
}
```

Work:

```json
{
  "window.title": "[Codex WORK] ${rootName}${separator}${activeEditorShort}",
  "workbench.colorCustomizations": {
    "titleBar.activeBackground": "#5B21B6",
    "titleBar.activeForeground": "#FFFFFF"
  }
}
```

The title is a local visual label. Confirm identity in Codex itself. A native title bar or workspace settings may affect what you see. These appearance settings are optional.

## 8. Create Ubuntu application-menu launchers

The following block creates two `.desktop` entries. It overwrites only the two named launcher files if you rerun it.

```bash
mkdir -p "$HOME/.local/share/applications"

cat > "$HOME/.local/share/applications/code-codex-personal.desktop" <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=VS Code - Codex Personal
Comment=Open the Personal Codex environment
Exec="$HOME/.local/bin/code-codex" personal %F
Icon=visual-studio-code
Terminal=false
Categories=Development;IDE;
StartupNotify=true
EOF

cat > "$HOME/.local/share/applications/code-codex-work.desktop" <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=VS Code - Codex Work
Comment=Open the Work Codex environment
Exec="$HOME/.local/bin/code-codex" work %F
Icon=visual-studio-code
Terminal=false
Categories=Development;IDE;
StartupNotify=true
EOF

chmod 644 "$HOME/.local/share/applications/code-codex-personal.desktop" \
          "$HOME/.local/share/applications/code-codex-work.desktop"
```

Press **Super**, search for **Codex Personal** or **Codex Work**, and select the matching entry. Menu refresh timing varies by desktop.

`Exec=` is parsed as a desktop-entry command, not a shell script. The setup block expands `$HOME` when writing the file, so the saved entry contains an absolute path. `%F` passes local paths as separate arguments. [Freedesktop launcher specification](https://specifications.freedesktop.org/desktop-entry-spec/latest/exec-variables.html).

Dock icons may group both instances together because they are the same VS Code application. Use the named application-menu entries or the keyboard shortcuts below when you need an unambiguous account choice.

### Optional: copy both launchers onto the Desktop

```bash
codex_desktop_dir="$(xdg-user-dir DESKTOP)"
cp "$HOME/.local/share/applications/code-codex-personal.desktop" "$codex_desktop_dir/"
cp "$HOME/.local/share/applications/code-codex-work.desktop" "$codex_desktop_dir/"
chmod +x "$codex_desktop_dir/code-codex-personal.desktop" \
         "$codex_desktop_dir/code-codex-work.desktop"
```

On Ubuntu desktops that support desktop icons, right-click each copied launcher and choose **Allow Launching** if offered. Desktop icon support depends on your desktop configuration; application-menu entries and keyboard shortcuts do not depend on desktop icons.

## 9. Add keyboard shortcuts

In Ubuntu Settings, open **Keyboard → View and Customize Shortcuts → Custom Shortcuts**. Labels can differ between Ubuntu releases.

Add these two entries. Replace `/home/YOUR_UBUNTU_USER` with your actual home directory. To print the exact shortcut commands for your machine:

```bash
printf '"%s" personal\n' "$HOME/.local/bin/code-codex"
printf '"%s" work\n' "$HOME/.local/bin/code-codex"
```

| Name | Command | Example shortcut |
| --- | --- | --- |
| Codex Personal | `"/home/YOUR_UBUNTU_USER/.local/bin/code-codex" personal` | Ctrl+Alt+1 |
| Codex Work | `"/home/YOUR_UBUNTU_USER/.local/bin/code-codex" work` | Ctrl+Alt+2 |

Choose unused key combinations if Ubuntu reports a conflict. Shortcut commands should use the absolute script path; do not assume `~` expands.

## 10. Daily use and opening projects

Use either the menu entries or shortcuts. You can also run these from Terminal:

```bash
"$HOME/.local/bin/code-codex" personal "/path/to/personal-project"
"$HOME/.local/bin/code-codex" work "/path/to/work-project"
```

Inside a launcher-opened window, **File → Open Folder** is also suitable. When selecting the other account from a terminal, use the wrapper again rather than plain `code .`.

Both accounts can open the same folder, but they then edit the same files. For simultaneous independent changes, use separate working copies or Git worktrees.

## 11. Confirm that both accounts stay separate

After you perform setup:

1. Keep Personal and Work open together.
2. Confirm a different account identity in each Codex sidebar.
3. In a **new** integrated terminal in each window, run:

   ```bash
   printenv CODEX_HOME
   ```

   Personal should end with `/codex-vscode/personal/codex`; Work should end with `/codex-vscode/work/codex`.

4. Close both isolated environments normally, reopen them through their launchers, and confirm each retained its intended identity.

A terminal variable is a useful diagnostic; the identity shown by Codex is the important check. Do not print the contents of `auth.json`.

**Acceptance before team adoption:** perform the checks above with two authorized accounts on a representative Ubuntu workstation. Record the Ubuntu, VS Code, and official extension versions, confirm each account/workspace identity, then verify persistence after closing every window for both environments and reopening them. A metadata check or an `auth.json` file alone does not establish a valid login. Repeat the check after a relevant client or policy change.

**Verified locally:** Python source checks; CustomTkinter and Tkinter rendering of all 15 tutorial stages; command-copy payloads; progress save/restore; and isolated setup-command checks using a substitute executable. The substitute does not authenticate or prove live VS Code account behavior. No real account was signed in, signed out, or changed for these checks.

## 12. Troubleshooting

### Both windows show the same account

- Confirm that you used `code-codex personal` and `code-codex work`.
- Check the Codex home paths as above.
- Check that the wrapper uses different `--user-data-dir` values and different Codex homes.
- Ensure neither Codex home is a symlink to the other or to the default home.
- Close all windows for the affected isolated environment and relaunch after correcting its setup.
- If the paths are correct, the browser may have authorized the same account twice. Reauthenticate only the incorrect environment using the right browser profile. This is a setup correction, not the daily switching workflow.

### A launcher opens ordinary VS Code

Use its named application-menu entry or direct script command. A generic dock icon, file association, or plain `code` command may target your default instance. Desktop grouping does not prove which Codex account is active.

### The Codex extension is missing

Install the official extension in that isolated instance. Each launcher has a separate extension directory. Do not add an account-switching extension.

### The browser chooses the wrong identity

Use separate browser profiles during initial sign-in and confirm the email/account on the authorization page. Complete one login flow at a time.

### Authentication does not persist

Check that the account's `config.toml` selects `file` rather than `ephemeral`, and that its directories remain writable by your user. Managed policies may require another credential store. Avoid changing organization requirements. Session revocation can still require a fresh login. [OpenAI credential-storage documentation](https://learn.chatgpt.com/docs/auth#credential-storage).

### My old settings, chats, skills, or approvals are missing

The isolated Codex homes start fresh. Your existing default home remains at `~/.codex`. Recreate the specific settings you need in each account's config; project instructions still apply. Review any copied configuration for absolute paths that could unintentionally reconnect account state.

### The account appears to use an API key

This guide assumes ChatGPT account sign-in. Check locally for API-key/provider settings or authentication variables inherited from your shell and remove unintended overrides for these launches. Do not display secret values in a support request. API billing is separate from ChatGPT subscription usage. [OpenAI authentication documentation](https://learn.chatgpt.com/docs/auth).

### Remote SSH or a development container behaves differently

This guide covers local VS Code on Ubuntu. An extension running on a remote host or in a container can use that environment's Codex storage. Local launcher variables alone do not establish remote account separation; configure the actual extension host separately.

### Portable VS Code ignores the selected directories

Portable mode's `data` directory can override `--user-data-dir` and `--extensions-dir`. Use the normal installed VS Code executable for this recipe. [VS Code advanced CLI options](https://code.visualstudio.com/docs/configure/command-line#advanced-cli-options).

## 13. Optional Codex CLI use

If you also have the standalone `codex` command available, target the same account home explicitly:

```bash
env -u CODEX_SQLITE_HOME CODEX_HOME="$HOME/.local/share/codex-vscode/personal/codex" codex
```

Or:

```bash
env -u CODEX_SQLITE_HOME CODEX_HOME="$HOME/.local/share/codex-vscode/work/codex" codex
```

The CLI and extension can share cached credentials when they use the same home. Signing out there affects that home. A plain `codex` command may use your default home. [OpenAI login-caching documentation](https://learn.chatgpt.com/docs/auth#login-caching).

## 14. Remove the launchers later

Close the isolated windows first. Remove their shortcuts in Ubuntu Settings, then remove the launch entries and script if you no longer need them:

```bash
rm -i "$HOME/.local/share/applications/code-codex-personal.desktop" \
      "$HOME/.local/share/applications/code-codex-work.desktop" \
      "$HOME/.local/bin/code-codex"
```

If you copied desktop launchers, remove those copies too. Account data remains in `~/.local/share/codex-vscode/personal` and `~/.local/share/codex-vscode/work`. Delete those directories manually only if you intend to discard their credentials, history, settings, and extensions. Your project folders are separate.

## Review record

Reviewed 23 October 2026.

The [Markdown guide](manual-setup.md) and a standalone tutorial named `Codex_Accounts_Tutorial.py` were recorded as corrected and checked as setup instructions. The Python tutorial is absent from this notes folder; the historical checks below were not repeated during note organization. Successful authentication of two real accounts and persistence across VS Code restarts remain unverified.

### Information checked

- OpenAI documents `CODEX_HOME` for the IDE extension and its authentication/configuration state. `CODEX_SQLITE_HOME` is separate, and a `sqlite_home` configuration setting takes precedence. [Official environment variables](https://learn.chatgpt.com/docs/config-file/environment-variables), [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference).
- File-based credential storage uses `auth.json` under the selected home. Credentials are cached, but expiry/revocation or policy can require reauthentication. The example explicitly uses plaintext credential files; organization storage requirements still apply. [Official authentication documentation](https://learn.chatgpt.com/docs/auth).
- VS Code documents separate `--user-data-dir` values for isolated environments; `--extensions-dir` selects extension storage. A normal second window or named profile alone does not supply the Codex-home separation used here. [Official VS Code CLI documentation](https://code.visualstudio.com/docs/configure/command-line).
- Desktop-entry `Exec` syntax and `%F` argument passing were checked against the [Freedesktop specification](https://specifications.freedesktop.org/desktop-entry-spec/latest/exec-variables.html).

This recipe combines documented controls. It is not an officially documented Codex multi-account switching feature. Both environments have the same Linux user's filesystem access.

### Corrections made

- Removed the original author's username and project paths from both shareable artifacts; added per-user shortcut-command generation.
- Documented Python 3.11+, Tkinter, optional CustomTkinter, executable selection, plaintext-token storage, configuration precedence, and the manual acceptance requirement.
- Moved clipboard-helper work off the GUI thread and added a timeout. Clipboard transport through the operating system was not exercised; command-copy payloads were checked without touching the user's clipboard.
- Replaced launcher's blocking stderr pipe with temporary-file capture, and guarded duplicate pending launches for each account.
- Made the full-guide view use the same personalized embedded content as the step instructions.
- Handled invalid extension-package metadata and checked the applied executable consistently.

### Local checks completed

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

### Before marking the workflow verified for the team

Complete section 11 of the guide on a representative workstation with two authorized accounts: confirm each identity/workspace, use both environments concurrently, close every window in both environments, and reopen using the named launchers. Record the Ubuntu, VS Code, and extension versions and the result. Confirm that the storage choice follows your team's policy.
