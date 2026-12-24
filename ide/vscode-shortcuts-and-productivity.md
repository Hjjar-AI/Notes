# VS Code shortcuts and productivity

Shortcuts below are the Windows and Linux defaults. On macOS replace `Ctrl` with `Cmd` and, for some entries, `Alt` with `Option`. A desktop environment can capture some combinations, especially `Ctrl+Alt+Arrow` on Linux; rebind the shortcut in **Preferences: Open Keyboard Shortcuts** if it does not reach the editor. Press `Ctrl+K Ctrl+S` to search the live list.

## Navigate

| Action | Shortcut |
| --- | --- |
| Command Palette (every command) | `Ctrl+Shift+P` |
| Quick Open a file by name | `Ctrl+P` |
| Go to line | `Ctrl+G` |
| Go to symbol in file | `Ctrl+Shift+O` |
| Go to symbol in workspace | `Ctrl+T` |
| Go to definition | `F12` |
| Peek definition | `Alt+F12` |
| Find all references | `Shift+F12` |
| Go back / forward | `Alt+Left` / `Alt+Right` |
| Toggle sidebar | `Ctrl+B` |
| Toggle integrated terminal | ``Ctrl+` `` |
| New terminal | ``Ctrl+Shift+` `` |
| Switch editor tab | `Ctrl+Tab` |
| Split editor | `Ctrl+\` |

## Edit

| Action | Shortcut |
| --- | --- |
| Move line up / down | `Alt+Up` / `Alt+Down` |
| Copy line up / down | `Shift+Alt+Up` / `Shift+Alt+Down` |
| Delete line | `Ctrl+Shift+K` |
| Toggle line comment | `Ctrl+/` |
| Toggle block comment | `Shift+Alt+A` |
| Select next occurrence of the word | `Ctrl+D` |
| Select all occurrences | `Ctrl+Shift+L` |
| Add a cursor with the mouse | `Alt+Click` |
| Rename symbol across files | `F2` |
| Quick fix or refactor | `Ctrl+.` |
| Format document | `Shift+Alt+F` |
| Expand / shrink selection | `Shift+Alt+Right` / `Shift+Alt+Left` |
| Fold / unfold block | `Ctrl+Shift+[` / `Ctrl+Shift+]` |
| Trigger suggestions | `Ctrl+Space` |

## Search and replace

| Action | Shortcut |
| --- | --- |
| Find in file | `Ctrl+F` |
| Replace in file | `Ctrl+H` |
| Search across the workspace | `Ctrl+Shift+F` |
| Toggle regex / case / whole word in the find box | `Alt+R` / `Alt+C` / `Alt+W` |

Regular expressions in the find box support capture groups; use `$1` in the replacement. Use **files to include** and **files to exclude** in the workspace search to limit it to, say, `src/**` and exclude `**/tests/**`.

## Debug and run

| Action | Shortcut |
| --- | --- |
| Start or continue debugging | `F5` |
| Run without debugging | `Ctrl+F5` |
| Toggle breakpoint | `F9` |
| Step over / into / out | `F10` / `F11` / `Shift+F11` |
| Open Problems panel | `Ctrl+Shift+M` |
| Open Source Control view | `Ctrl+Shift+G` |

## Command line

```bash
code .                          # open the current folder
code -r file.py                 # reuse the current window
code --diff old.txt new.txt     # compare two files
code --list-extensions          # list installed extensions
code --install-extension ms-python.python
```

## Habits worth building

- Use `Ctrl+P` with `@` to jump to symbols in a file (`Ctrl+P` then `@`), `:` to go to a line, and `#` to search workspace symbols.
- Learn multi-cursor editing (`Ctrl+D`, `Ctrl+Shift+L`) before reaching for a regular expression.
- Keep one profile per kind of work, and turn off extensions that duplicate each other.
- Use **Zen Mode** (`Ctrl+K Z`) when reading code or writing documentation.
- Define snippets with **Snippets: Configure User Snippets** for text you type repeatedly.
- Enable **Settings Sync** only after checking what it uploads. Do not sync files that hold tokens or private paths.

Related: [settings, tasks and launch](vscode-settings-tasks-and-launch.md), [Git in VS Code](git-in-vscode.md). [IDE index](README.md)
