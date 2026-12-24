# MultiCodex

Generate a text guide for adding one Codex account to local VS Code on Ubuntu, alongside the account you already use. Run the generator again with a different label to add another account. Your existing account stays in normal VS Code.

## Requirements

- Python 3; standard library only. No pip packages or requirements file needed.
- Installed VS Code and Bash on the machine being configured.
- An additional account with Codex access, and a browser for its initial login.

This recipe covers local installed VS Code. Portable mode, Remote SSH and development containers require separate handling.

## Generate and follow the commands

```bash
cd "/mnt/Common/IT Projects/MultiCodex"
python3 codex_accounts_commands.py
```

The script asks for:

1. **VS Code executable:** accept the detected path, or find it with `command -v code`. Snap installations may use `/snap/bin/code`.
2. **New account label:** a local nickname such as `work`, `personal` or `work2`. Use lowercase letters, digits, underscores or hyphens, starting with a letter; maximum 32 characters. This is not your email or password.
3. **Optional project folder:** enter an existing folder, or press Enter to skip. Enter paths without surrounding quotation marks; spaces are supported.
4. **Desktop shortcut:** defaults to yes. Confirm the detected Desktop folder, or choose another existing folder. The shortcut opens the new account's VS Code environment. Choose no to keep only the application-menu entry.
5. **Output text file:** defaults to `codex-LABEL-commands.txt` in the current working directory. Existing files are never overwritten; choose another filename if necessary.

Open the generated text file and copy one numbered section at a time into an ordinary Bash terminal:

1. Create the new account's storage, launcher script, application-menu entry and optional Desktop shortcut. Continue only if setup reports success.
2. Launch its VS Code window, install the official **Codex by OpenAI** extension (`openai.chatgpt`), and sign in with the additional ChatGPT account. If the browser selects your existing account, use a different browser profile or private window for the login URL.
3. Verify the identity shown in the Codex sidebar. Close all windows of the new environment, reopen through its launcher, and verify that the intended login persists. Keep normal VS Code available for your original account.

Generating the text file does not run setup, install extensions or change authentication. Running the commands is a separate step. Initial login is manual; sessions can later expire or be revoked.

## Daily use and adding more accounts

Use normal VS Code for your original account. For an added account, use its **VS Code - Codex LABEL** application-menu entry, or run its launcher. For example, for label `work`:

```bash
"$HOME/.local/bin/code-codex-work"
"$HOME/.local/bin/code-codex-work" "/path/to/project"
```

If you selected a Desktop shortcut, right-click it and choose **Allow Launching** if offered, then open it to launch that account. Desktop icons depend on your Ubuntu desktop configuration; the application-menu entry remains available. No shortcut for the generator itself is created.

The project prompt supplies a folder in the generated launch commands; it does not lock the launcher to that folder. File → Open Folder also works.

Run the Python script again with another label to add more accounts. Each receives separate storage and a launcher. An existing label is rejected to preserve its files; reopen that account with its existing launcher instead of repeating setup. If you generated commands but have not run setup, choose a different output filename to generate another guide for the same label.

## Files and storage

Keep `codex_accounts_commands.py` and this README. Keep generated command guides for reference if useful; no additional supporting files are required. Guides contain local paths and labels, not login credentials.

After you execute setup for a label, it creates:

| Location | Purpose |
| --- | --- |
| `~/.local/share/codex-vscode/LABEL/codex/` | Separate Codex configuration, credentials and local state |
| `~/.local/share/codex-vscode/LABEL/vscode/` | Separate VS Code settings and user data |
| `~/.local/share/codex-vscode/LABEL/extensions/` | Extensions for this environment |
| `~/.local/bin/code-codex-LABEL` | Account launcher |
| `~/.local/share/applications/code-codex-LABEL.desktop` | Application-menu entry |
| Selected Desktop folder: `code-codex-LABEL.desktop` | Optional executable shortcut for this account |

Setup refuses existing account roots or launcher files before writing. A failed setup can leave partial files; inspect the reported problem before continuing. Do not remove an account directory merely to bypass this check: it may contain credentials and history.

The selected `file` credential store saves plaintext tokens inside the private Codex directory. Do not share `auth.json` or copy credentials between environments. Follow any organization credential-storage requirements. Review intentional inherited API-key/provider configuration before signing in. Keep any manually added `sqlite_home` override separate per account.

These environments share your Linux user's file permissions. If two windows open the same project, they edit the same files. Use separate working copies or Git worktrees when independent changes are needed. Recreate approved settings and skills selectively; the generator does not copy your default Codex home.

## Verification status and references

Reviewed on 11 November 2026 against the documented controls: [CODEX_HOME and state locations](https://learn.chatgpt.com/docs/config-file/environment-variables), [credential storage](https://learn.chatgpt.com/docs/auth#credential-storage), and [VS Code instance isolation](https://code.visualstudio.com/docs/configure/command-line#isolating-vs-code-instances).

Fake setup checks passed using a temporary home directory, substitute VS Code executable and temporary Desktop folder; see [verification results](fake-verification.md). Generated Bash syntax, launch arguments, isolated storage, private permissions, Desktop/menu entries, repeated setup protection and input rejection were checked. No real VS Code launch, extension installation, account login or Desktop launch occurred. Confirm the identities and restart behavior on your machine before relying on the setup.

[Parent index](../README.md)

## All files in this folder

- [Fake setup verification](fake-verification.md)
- [Two-Codex-Accounts-VS-Code-Ubuntu](manual-setup.md)
