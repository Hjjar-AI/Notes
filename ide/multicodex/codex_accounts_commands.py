#!/usr/bin/env python3
"""Ask for one additional Codex environment and write a Bash command guide.

Python 3 standard library only. Run on the Ubuntu machine you want to configure.
This program only writes the requested text file; it never runs setup commands.
"""

import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys


def ask(prompt, default=""):
    suffix = " [{}]".format(default) if default else ""
    value = input(prompt + suffix + ": ").strip() or default
    if any(ord(char) < 32 or ord(char) == 127 for char in value):
        raise ValueError("Inputs must be on one line without control characters.")
    return value


def account_label(prompt, default):
    while True:
        value = ask(prompt, default)
        if re.fullmatch(r"[a-z][a-z0-9_-]{0,31}", value):
            return value
        print("Use 1-32 lowercase letters, digits, underscores or hyphens; start with a letter.")


def absolute_path(value):
    # Do not resolve symlinks: /snap/bin/code may intentionally point to snap.
    return Path(os.path.abspath(os.path.expanduser(value)))


def desktop_argument(value):
    """Quote an Exec argument for both desktop-entry parsing layers."""
    value = value.replace("%", "%%")
    value = re.sub(r'([\\"`$])', r"\\\1", value)
    return '"' + value.replace("\\", "\\\\") + '"'


def write_command(path, content):
    """A quoted heredoc preserves literal shell characters in generated files."""
    delimiter = "CODEX_SETUP_FILE_END"
    if delimiter in content.splitlines():
        raise ValueError("Input conflicts with the shell heredoc delimiter.")
    return "cat > {} <<'{}'\n{}\n{}".format(
        shlex.quote(str(path)), delimiter, content.rstrip("\n"), delimiter
    )


def make_guide(home, code, label, project, desktop_dir=None):
    quote = lambda path: shlex.quote(str(path))
    base = home / ".local/share/codex-vscode"
    bin_dir = home / ".local/bin"
    applications = home / ".local/share/applications"
    shortcut = desktop_dir / ("code-codex-" + label + ".desktop") if desktop_dir else None
    entries = []
    for label, project in [(label, project)]:
        root = base / label
        entries.append((label, project, root, bin_dir / ("code-codex-" + label),
                        applications / ("code-codex-" + label + ".desktop")))

    lines = [
        "# ADDITIONAL CODEX ACCOUNT — LOCAL UBUNTU / INSTALLED VS CODE",
        "# Generated for this Linux home: " + str(home),
        "# Read this guide, then copy one numbered section at a time into Bash.",
        "# Complete setup, then sign in before following the verification section.",
        "# No sudo, extra Linux user, or account-switching extension is needed.",
        "# Your existing account stays in normal VS Code. No sign-out is needed.",
        "# This new environment starts fresh; your default ~/.codex is not copied.",
        "# Run the generator again with a different label for another account.",
        "# Use normal installed VS Code, not portable mode, Remote SSH or containers.",
        "# Review intentional API-key/provider settings and organization policies first.",
        "# File credential storage saves plaintext tokens in private account directories.",
        "# Do not enable Settings Sync initially; review settings/skills individually.",
        "# Both environments have your Linux user's filesystem access.",
        "",
        "# 1. CREATE STORAGE, WRAPPERS AND APPLICATION-MENU ENTRIES",
        "# Existing account roots/launchers cause a stop before any setup writes.",
        "# To use different names, rerun the generator; do not delete existing data.",
        "(",
        "set -euo pipefail",
        "umask 077",
        "if [ \"$(id -u)\" -eq 0 ]; then",
        "  echo 'Run as your ordinary Linux user, without sudo.' >&2; exit 1",
        "fi",
        "if [ \"$HOME\" != " + quote(home) + " ]; then",
        "  echo 'This guide was generated for a different home directory.' >&2; exit 1",
        "fi",
        "[ -x " + quote(code) + " ] || { echo 'VS Code executable missing.' >&2; exit 1; }",
    ]
    destinations = [path for _, _, root, wrapper, desktop in entries
                    for path in (root, wrapper, desktop)]
    if shortcut:
        destinations.append(shortcut)
        lines.append("[ -d " + quote(desktop_dir)
                     + " ] || { echo 'Desktop folder missing.' >&2; exit 1; }")
    lines += [
        "for destination in " + " ".join(map(quote, destinations)) + "; do",
        '  if [ -e "$destination" ] || [ -L "$destination" ]; then',
        '    printf \'Already exists; setup stopped: %s\\n\' "$destination" >&2; exit 1',
        "  fi",
        "done",
        "mkdir -p " + quote(bin_dir) + " " + quote(applications),
    ]
    for label, _, root, wrapper, desktop in entries:
        codex = root / "codex"
        vscode = root / "vscode"
        extensions = root / "extensions"
        user = vscode / "User"
        lines += [
            "mkdir -p " + " ".join(map(quote, (codex, user, extensions))),
            "chmod 700 " + " ".join(map(quote, (root, codex, vscode, user, extensions))),
            write_command(codex / "config.toml", 'cli_auth_credentials_store = "file"\n'),
            "chmod 600 " + quote(codex / "config.toml"),
        ]
        settings = {"window.title": "[Codex " + label.upper()
                    + "] ${rootName}${separator}${activeEditorShort}"}
        lines.append(write_command(user / "settings.json", json.dumps(settings, indent=2)))
        wrapper_source = "\n".join([
            "#!/usr/bin/env bash",
            "set -euo pipefail",
            "umask 077",
            "exec env -u VSCODE_IPC_HOOK_CLI -u CODEX_SQLITE_HOME \\",
            "  CODEX_HOME=" + quote(codex) + " \\",
            "  " + quote(code) + " \\",
            "  --user-data-dir " + quote(vscode) + " \\",
            "  --extensions-dir " + quote(extensions) + " \\",
            '  --new-window "$@"',
        ])
        lines += [write_command(wrapper, wrapper_source), "chmod 700 " + quote(wrapper)]
        desktop_source = "\n".join([
            "[Desktop Entry]", "Type=Application", "Name=VS Code - Codex " + label,
            "Exec=" + desktop_argument(str(wrapper)) + " %F",
            "Icon=visual-studio-code", "Terminal=false", "Categories=Development;IDE;",
            "StartupNotify=true",
        ])
        lines += [write_command(desktop, desktop_source), "chmod 644 " + quote(desktop)]
        if shortcut:
            lines += ["cp " + quote(desktop) + " " + quote(shortcut),
                      "chmod 700 " + quote(shortcut)]
    lines += ["echo 'Setup complete. Continue with section 2.'", ")", ""]

    for index, (label, project, root, wrapper, _) in enumerate(entries, start=2):
        launch = quote(wrapper) + (" " + quote(project) if project else "")
        lines += [
            "# {}. OPEN {} AND SIGN IN".format(index, label.upper()),
            launch,
            "# In this window: Ctrl+Shift+X > install Codex by OpenAI (openai.chatgpt).",
            "# Open its sidebar > Sign in with ChatGPT > choose the intended account.",
            "# Finish login and confirm the account identity before the next section.",
            "# If the browser selects the wrong account, use another browser profile",
            "# or a private window for that login URL. Complete logins one at a time.",
            "# In a NEW integrated terminal in this window, run:",
            "printenv CODEX_HOME",
            "# Expected: " + str(root / "codex"),
            "",
        ]
    lines += [
        "# 3. VERIFY AND USE DAILY",
        "# Keep your normal VS Code open alongside this account's window.",
        "# Confirm the intended account identity in each Codex sidebar.",
        "# Close every window of the NEW environment, reopen with the command below,",
        "# and confirm it retained its identity. Sessions may expire/revoke.",
    ]
    for _, project, _, wrapper, _ in entries:
        lines.append(quote(wrapper) + (" " + quote(project) if project else ""))
    lines += [
        "# Or use Super and search for 'VS Code - Codex " + label + "'.",
        "# For keyboard shortcuts, use the absolute wrapper commands above in Settings.",
        "# Always choose the matching launcher; plain 'code' uses normal routing.",
        "# If both edit the same project, they edit the same files. Use separate",
        "# working copies or Git worktrees for independent simultaneous changes.",
        "# Keep any manually added sqlite_home override separate per account.",
        "# Never print/share auth.json. Existing default credentials remain in place.",
        "",
        "# SOURCES (reviewed 2026-11-11; live two-account login is not verified here)",
        "# https://learn.chatgpt.com/docs/config-file/environment-variables",
        "# https://learn.chatgpt.com/docs/auth#credential-storage",
        "# https://code.visualstudio.com/docs/configure/command-line#isolating-vs-code-instances",
        "",
    ]
    if shortcut:
        lines += [
            "# DESKTOP SHORTCUT: " + str(shortcut),
            "# Right-click it and choose Allow Launching if Ubuntu offers that option.",
            "# The shortcut opens this account's VS Code environment.",
            "# Desktop icon support depends on your desktop environment.",
            "",
        ]
    return "\n".join(lines)


def main():
    print("Add one Codex account alongside your existing account in VS Code on Ubuntu.")
    print("Keep using normal VS Code for your existing account.")
    print("Run this script again with a different label to add another account.")
    print("No passwords, emails or tokens needed. Setup commands will NOT be executed.\n")
    code = absolute_path(ask("VS Code executable", shutil.which("code") or "/usr/bin/code"))
    if not code.is_file() or not os.access(code, os.X_OK):
        raise ValueError("Choose an existing executable (find it with: command -v code).")
    home = Path.home()
    while True:
        label = account_label("New account label (a nickname, not your email)", "work")
        destinations = (
            home / ".local/share/codex-vscode" / label,
            home / ".local/bin" / ("code-codex-" + label),
            home / ".local/share/applications" / ("code-codex-" + label + ".desktop"),
        )
        if not any(path.exists() or path.is_symlink() for path in destinations):
            break
        print("That label already has setup files. Choose a new label, e.g. work2.")
        print("To reopen that existing account, use its application-menu launcher.")
    value = ask("Project folder (optional; Enter skips)")
    project = absolute_path(value) if value else None
    if project and not project.is_dir():
        raise ValueError("Project folder does not exist: " + str(project))
    desktop_dir = None
    while True:
        answer = ask("Create a Desktop shortcut for this new account? (y/n)", "y").lower()
        if answer in ("y", "yes", "n", "no"):
            break
        print("Enter y or n.")
    if answer in ("y", "yes"):
        suggested = home / "Desktop"
        if shutil.which("xdg-user-dir"):
            result = subprocess.run(["xdg-user-dir", "DESKTOP"], capture_output=True,
                                    text=True, check=False)
            if result.returncode == 0 and result.stdout.strip():
                suggested = absolute_path(result.stdout.strip())
        while True:
            desktop_dir = absolute_path(ask("Desktop folder", str(suggested)))
            if desktop_dir.is_dir():
                break
            print("Choose an existing Desktop folder. No folder has been created.")
    output = absolute_path(ask("Output text file", "codex-" + label + "-commands.txt"))
    guide = make_guide(home, code, label, project, desktop_dir)
    # Exclusive creation preserves existing files, including symlink targets.
    with output.open("x", encoding="utf-8") as handle:
        handle.write(guide)
    print("\nCreated: " + str(output))
    print("Open it and copy each numbered section into Bash in order.")
    print("Sign in to the new account once; use its launcher afterward.")
    print("Your existing account remains available through normal VS Code.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, EOFError) as error:
        print("Stopped: " + str(error), file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nCancelled.", file=sys.stderr)
        sys.exit(130)
