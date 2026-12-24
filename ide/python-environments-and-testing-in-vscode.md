# Python environments and testing in VS Code

- [Create and select an environment](#create-and-select-an-environment)
- [Pin dependencies](#pin-dependencies)
- [Lint and format with Ruff](#lint-and-format-with-ruff)
- [Run and debug tests](#run-and-debug-tests)
- [Common problems](#common-problems)

## Create and select an environment

One virtual environment per project keeps dependency versions separate.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Linux and macOS
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. If scripts are blocked, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once. See the [PowerShell cheat sheet](../systems/windows/powershell-and-winget-cheat-sheet.md).

Then run **Python: Select Interpreter** from the Command Palette and choose `.venv`. The selection appears in the status bar. A new integrated terminal activates it automatically when the Python extension is active.

Check which interpreter is really running:

```bash
python -c "import sys; print(sys.executable)"
python -m pip --version
```

Use `python -m pip`, not a bare `pip`, so the package goes into the interpreter you just inspected.

## Pin dependencies

| Goal | Command |
| --- | --- |
| Record exact installed versions | `python -m pip freeze > requirements.txt` |
| Keep direct dependencies separate | Hand-maintain `requirements.in`, and compile a locked file with a tool such as `pip-tools` |
| Reproduce an environment | Create a fresh `.venv`, then `python -m pip install -r requirements.txt` |
| Find outdated packages | `python -m pip list --outdated` |

Add `.venv/` to `.gitignore`. Never commit the environment folder.

## Lint and format with Ruff

Ruff is a fast linter and formatter. Install it in the environment, configure it in `pyproject.toml`, and let the VS Code extension use the same settings.

```toml
[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "B"]
```

Settings for format on save:

```json
{
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": { "source.organizeImports": "explicit" }
  }
}
```

Run the same checks outside the editor so CI and teammates see identical results:

```bash
ruff check .
ruff format --check .
```

Set `target-version` to the oldest Python the project must support.

## Run and debug tests

Configure pytest discovery in `pyproject.toml` and in workspace settings:

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
```

```json
{
  "python.testing.pytestEnabled": true,
  "python.testing.unittestEnabled": false,
  "python.testing.pytestArgs": ["tests"]
}
```

Open the Testing view (beaker icon), refresh discovery, and use the run and **Debug Test** icons beside a test or folder. From a terminal:

```bash
python -m pytest                      # everything
python -m pytest tests/test_api.py -k login -x   # one file, name filter, stop at first failure
python -m pytest --lf                 # re-run only the last failures
python -m pytest -vv -s               # verbose, show print output
```

For app-specific fixtures with Django and Flask, see [Testing Django and Flask with pytest](../backend/testing/testing-django-and-flask-with-pytest.md).

## Common problems

| Symptom | Likely cause and fix |
| --- | --- |
| Imports are underlined but the code runs | The editor is using a different interpreter. Reselect `.venv`. |
| `ModuleNotFoundError` only in tests | The project is not importable. Add a `src` layout with `pip install -e .`, or set `pythonpath = ["."]` under `[tool.pytest.ini_options]`. |
| Test discovery finds nothing | Check `testpaths`, file names (`test_*.py`) and the **Python** output log for collection errors. |
| Terminal does not auto-activate | Confirm the interpreter is selected and the setting `python.terminal.activateEnvironment` is enabled. |
| Two Python installs confuse tools | Run `which -a python` (Linux) or `where python` (Windows) and remove stray entries from `PATH`. |

Related: [settings, tasks and launch](vscode-settings-tasks-and-launch.md), [Software Design references](../software-design/references/README.md). [IDE index](README.md)
