# Claude Desktop profiles on Linux

Run this from the directory containing the script. It opens the interactive create wizard.

```bash
./claude_profiles.py
```

Run the same command for each additional account and give each profile a different name. The script creates local launchers and directories. Use the launcher to sign in or register with Claude. Your existing account stays in the installed app.

## Setup and usage

Use Python 3.8 or newer and install the official Claude Desktop package for Linux. The script needs no Python packages or administrator access. If the script lost its executable bit when copied, run `chmod +x claude_profiles.py` or use `python3 claude_profiles.py`. [Install Claude Desktop](https://support.claude.com/en/articles/10065433-install-claude-desktop)

```bash
./claude_profiles.py create --profile work --name "Claude (Work)" --dry-run
./claude_profiles.py create --profile work --name "Claude (Work)" --yes
./claude_profiles.py create --profile client --desktop-shortcut --yes
./claude_profiles.py list
./claude_profiles.py show work
./claude_profiles.py doctor work
```

The wizard uses defaults when you press Enter and previews changes before asking for confirmation. Use `--interactive` with flags to prompt for omitted settings. Rerunning `create` for an existing profile prefills its launcher settings. Changed launchers show a diff and get a timestamped backup. `--force` skips the overwrite confirmation. An identical rerun keeps the existing files. Use `create --help` for the binary, icon, data directory, window class, and other options. Keep account credentials, tokens, and login links out of the wizard and CLI flags.

On Plasma, right-click the new launcher in the menu and choose **Pin to Task Manager**. Use `--alias` to print a shell alias. `--write-alias` adds a marked block in `.bashrc` or `.zshrc`. Select the shell with `--alias-shell` if needed. If you change the launch arguments later, rerun with `--write-alias` to update that block.

## Sign in with each account

1. Open the installed Claude launcher and confirm your current account is signed in.
2. Make your work browser profile or a private window the last active browser window. Open your new Claude launcher and click **Sign in**.
3. Check that the sign-in page opens in the intended browser profile before continuing. After signing in, check the account shown in the new Claude window and in the installed app.

The current `claude://` handler receives browser callbacks. Selecting a browser profile helps select the right browser account, while the callback can still open the installed Claude app. Run `./claude_profiles.py doctor work` to see which launcher owns the handler. If the callback does not reach the new profile, stop and check which account each window shows before trying again. [Log in to your Claude account](https://support.claude.com/en/articles/13189465-log-in-to-your-claude-account)

## What is verified and what needs a live check

- **Desktop data.** Electron supports `--user-data-dir`. The launcher gives each profile a different path for session data. Verify that your installed Claude build opens both profiles and that each login survives a restart. [Electron application paths](https://www.electronjs.org/docs/latest/api/app/) · [Electron flag handling](https://github.com/electron/electron/blob/main/shell/app/electron_main_delegate.cc)
- **Taskbar grouping.** The launcher sets `--class` and `StartupWMClass` for X11. Native Wayland uses an app ID and may still group the windows together. The wizard can pass `--ozone-platform-hint=auto`, and its effect depends on the Electron version. [Desktop Entry Specification](https://specifications.freedesktop.org/desktop-entry/latest-single/) · [Electron platform changes](https://www.electronjs.org/docs/latest/breaking-changes/)
- **Claude Code and MCP.** Claude Code documents `CLAUDE_CONFIG_DIR`. The Desktop Code tab needs a live check. Use `--no-claude-code-isolation` to leave the variable alone. The local MCP filename is `claude_desktop_config.json`. `doctor` checks common profile and installed-app locations and prints the paths it finds. A file's presence alone cannot establish which one the running app uses. [Claude Code settings](https://code.claude.com/docs/en/settings) · [Claude Desktop local MCP](https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop)
- **Keyring.** The default leaves password storage to Claude and your desktop. `--password-store basic` uses weaker local protection. On Plasma, check that KDE Wallet is available and unlocked if sign-in does not persist. `doctor` flags a possible conflict when KDE Wallet and GNOME Keyring are both installed on Plasma.
- **Cowork.** Linux Cowork uses a QEMU/KVM virtual machine. Test it with both profiles open before relying on it. [Linux Cowork requirements](https://support.claude.com/en/articles/10065433-install-claude-desktop)

## Remove a profile or uninstall the tool

```bash
./claude_profiles.py remove work --dry-run
./claude_profiles.py remove work
```

Plain `remove` removes the launchers and keeps the profile data. To delete the profile's managed data and Code directories, quit Claude in that profile and run `./claude_profiles.py remove work --purge`. Type the exact profile name to confirm. If you already removed its launcher, recreate the same profile first, supplying its original directory flags if you used custom paths.

To uninstall the tool, remove the managed profiles you no longer want and delete `claude_profiles.py`. You can also delete its timestamped `.desktop.*.bak` files and remove any `claude-profiles` blocks you chose to add to your shell startup file. The installed Claude app and its account remain available.

## Manual checklist

- Open the installed app and the new profile side by side. Confirm the windows show different accounts.
- Confirm the taskbar groups them under separate icons on your desktop.
- Quit both and relaunch them. Confirm each account is still signed in.
- Reboot, launch both again, and check sign-in persistence.
- Set a different local MCP configuration in each profile. Use `doctor` and the app settings to confirm each profile uses its own file.
- Change a Desktop Code tab setting in one profile. Confirm the other profile still has its original setting.
- If you use Cowork, start it with both profiles open and verify it works in each.
