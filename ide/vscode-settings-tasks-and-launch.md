# VS Code settings, tasks and launch configurations

- [Where settings live](#where-settings-live)
- [A workspace settings file](#a-workspace-settings-file)
- [Tasks](#tasks)
- [Launch configurations and debugging](#launch-configurations-and-debugging)
- [Variables you can use](#variables-you-can-use)
- [What to commit and what to keep private](#what-to-commit-and-what-to-keep-private)

The files under `.vscode/` are JSON with comments (JSONC). VS Code accepts comments and trailing commas there; plain JSON parsers do not. Examples below that contain comments are marked `jsonc`.

## Where settings live

| Layer | Location | Use it for |
| --- | --- | --- |
| User | Per-user `settings.json` (Command Palette: **Preferences: Open User Settings (JSON)**) | Personal editor behavior that applies everywhere |
| Remote | Stored on the remote machine, container or WSL distribution | Settings that only make sense there |
| Workspace | `.vscode/settings.json` in the opened folder | Project conventions shared by everyone who opens the folder |
| Workspace folder | `.vscode/settings.json` inside one folder of a multi-root workspace | Per-folder differences |
| Language override | `"[python]": { ... }` blocks in any layer | Settings for one language only |

A more specific layer overrides a broader one: workspace over remote over user over defaults. A **profile** (gear icon, **Profiles**) bundles settings, extensions and keybindings so that, for example, a Python profile and a web profile do not interfere.

## A workspace settings file

```jsonc
{
  // Keep files tidy on save
  "files.trimTrailingWhitespace": true,
  "files.insertFinalNewline": true,
  "editor.formatOnSave": true,

  // Do not index or search generated folders
  "files.exclude": { "**/__pycache__": true, "**/.pytest_cache": true },
  "search.exclude": { "**/node_modules": true, "**/.venv": true, "**/dist": true },
  "files.watcherExclude": { "**/node_modules/**": true, "**/.venv/**": true },

  // Python
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "[python]": { "editor.defaultFormatter": "charliermarsh.ruff" },

  // Web
  "[javascript][typescript][vue][json]": { "editor.tabSize": 2 }
}
```

On Windows the interpreter is `${workspaceFolder}\\.venv\\Scripts\\python.exe`. A single file shared between Linux and Windows users should not hard-code the path; let each person pick the interpreter with **Python: Select Interpreter**.

## Tasks

A task runs a command from the Command Palette (**Tasks: Run Task**) or a keybinding, and can feed errors into the Problems panel through a `problemMatcher`.

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "test",
      "type": "shell",
      "command": "python -m pytest -q",
      "group": { "kind": "test", "isDefault": true },
      "problemMatcher": []
    },
    {
      "label": "serve",
      "type": "shell",
      "command": "python manage.py runserver",
      "isBackground": true,
      "problemMatcher": []
    },
    {
      "label": "check",
      "dependsOn": ["test"],
      "dependsOrder": "sequence",
      "problemMatcher": []
    }
  ]
}
```

Tips:

- `group.isDefault: true` makes the task the target of **Tasks: Run Test Task** or **Run Build Task**.
- Use `dependsOn` with `dependsOrder: "sequence"` to chain tasks.
- Per-OS differences go in `"windows": { "command": "..." }` and `"linux": { ... }` blocks inside a task.
- Tasks run in the integrated terminal with the same environment, so an activated virtual environment is inherited if it was active when the terminal opened.

## Launch configurations and debugging

`.vscode/launch.json` defines how the debugger starts or attaches. Press **F5** to run the selected configuration.

```jsonc
{
  "version": "0.2.0",
  "configurations": [
    {
      // Debug the file that is currently open
      "name": "Python: current file",
      "type": "debugpy",
      "request": "launch",
      "program": "${file}",
      "console": "integratedTerminal",
      "justMyCode": true
    },
    {
      // Django: --noreload prevents a second process the debugger cannot follow
      "name": "Django: runserver",
      "type": "debugpy",
      "request": "launch",
      "program": "${workspaceFolder}/manage.py",
      "args": ["runserver", "--noreload"],
      "django": true,
      "envFile": "${workspaceFolder}/.env"
    },
    {
      "name": "Node: server",
      "type": "node",
      "request": "launch",
      "program": "${workspaceFolder}/server.js",
      "envFile": "${workspaceFolder}/.env"
    },
    {
      // Attach to a process that was started with debugpy listening
      "name": "Python: attach",
      "type": "debugpy",
      "request": "attach",
      "connect": { "host": "localhost", "port": 5678 }
    }
  ],
  "compounds": [
    {
      "name": "API + frontend",
      "configurations": ["Django: runserver", "Node: server"]
    }
  ]
}
```

Older Python extension versions used `"type": "python"`. If a configuration is reported as unknown, check the installed Python and Python Debugger extensions.

Debugging habits that save time:

- Use **conditional breakpoints** (right-click the gutter) instead of `print` inside loops.
- **Logpoints** print a message without changing code, which is safer than adding and later removing a log line.
- Use the **Debug Console** to evaluate expressions in the current frame.
- Debug a single failing test from the Testing view with **Debug Test**, not the whole suite.
- To debug code running on another machine or in a container, forward the debug port and use an `attach` configuration. See [Dev Containers and remote development](dev-containers-and-remote-development.md).

## Variables you can use

| Variable | Meaning |
| --- | --- |
| `${workspaceFolder}` | Folder opened in VS Code |
| `${file}` | Currently open file |
| `${fileBasenameNoExtension}` | Open file name without extension |
| `${relativeFile}` | Open file relative to the workspace folder |
| `${env:NAME}` | Value of an environment variable |
| `${input:id}` | Prompt defined in an `inputs` array |
| `${command:...}` | Result of a command, such as `${command:python.interpreterPath}` |

## What to commit and what to keep private

| File | Share it? |
| --- | --- |
| `.vscode/settings.json` | Yes, if every setting is a project convention. Remove personal paths. |
| `.vscode/tasks.json` | Yes, when tasks are documented project commands |
| `.vscode/launch.json` | Yes, without secrets. Reference an `envFile` instead of embedding values. |
| `.vscode/extensions.json` | Yes. `{"recommendations": ["ms-python.python"]}` suggests extensions without forcing them. |
| `.env` | No. Add it to `.gitignore` and share a synthetic `.env.example`. |

Related: [Git in VS Code](git-in-vscode.md), [shortcuts and productivity](vscode-shortcuts-and-productivity.md), [Python environments and testing](python-environments-and-testing-in-vscode.md). [IDE index](README.md)

## Tasks that need nvm on Linux

VS Code tasks run a non-interactive shell, so tools installed through nvm may be missing. Run the task through an interactive shell, or set this in `.vscode/settings.json` (or in the `settings` object of a multi-root `.code-workspace` file), then reload the window:

```json
{
  "terminal.integrated.automationProfile.linux": {
    "path": "/usr/bin/bash",
    "args": ["-i"]
  }
}
```

For a one-terminal launcher, offer `configure` (create `.env` only if absent) and `check` (prerequisites and ports, without touching the database), and have Ctrl+C stop every process it started.

*From project documents supplied on 23 December 2026; not re-tested here.*
