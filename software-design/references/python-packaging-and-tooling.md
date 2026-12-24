# Python packaging and tooling

- [Pick a workflow](#pick-a-workflow)
- [The project file: pyproject.toml](#the-project-file-pyprojecttoml)
- [Workflow A: venv and pip](#workflow-a-venv-and-pip)
- [Workflow B: uv](#workflow-b-uv)
- [Lock and pin dependencies](#lock-and-pin-dependencies)
- [Build and publish a package](#build-and-publish-a-package)
- [Manage Python versions](#manage-python-versions)
- [Troubleshooting](#troubleshooting)

Editor integration (interpreter selection, Ruff, pytest) is in [Python environments and testing in VS Code](../../ide/python-environments-and-testing-in-vscode.md). Testing patterns are in [Testing Django and Flask with pytest](../../backend/testing/testing-django-and-flask-with-pytest.md). Packaging a desktop program is a different problem; see [Windows executable packaging](../../operations/deployment/windows-packaging.md).

## Pick a workflow

| Situation | Use |
| --- | --- |
| Small script or a server with pinned `requirements.txt` | `venv` and `pip` |
| A project you want locked, reproducible and quick to set up | `uv` (a single fast tool for environments, locking and running) |
| A library others install | `pyproject.toml` plus `python -m build` |
| Several Python versions side by side | `uv python`, `pyenv`, or distribution packages |

All approaches read the same `pyproject.toml` standard, so you can move between them.

## The project file: pyproject.toml

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "demo-pkg"
version = "0.1.0"
description = "Example package"
requires-python = ">=3.10"
dependencies = ["requests>=2.31"]

[project.optional-dependencies]
dev = ["pytest>=8", "ruff"]

[project.scripts]
demo = "demo_pkg.cli:main"

[tool.setuptools.packages.find]
where = ["src"]
```

| Section | Purpose |
| --- | --- |
| `[build-system]` | Which backend builds the package (setuptools, hatchling, flit and others all work) |
| `[project]` | Name, version, Python range and **runtime** dependencies |
| `[project.optional-dependencies]` | Extras such as `dev`, installed with `pip install ".[dev]"` |
| `[project.scripts]` | Creates a command (`demo`) that calls `demo_pkg.cli:main` |
| `[tool.*]` | Settings for Ruff, pytest and other tools |

Use the **src layout** (`src/demo_pkg/`). It stops tests from importing your working directory by accident, so they exercise the installed package.

Dependency ranges: constrain what you know works (`>=2.31`), not an exact version, in a library. Exact versions belong in a lock file for an application.

## Workflow A: venv and pip

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"     # editable install of this project plus dev extras
python -m pip install -r requirements.txt   # or: install from a pinned file
python -m pip freeze > requirements.txt
```

`-e` makes the installed package point at your source, so edits take effect without reinstalling. On Windows use `.venv\Scripts\Activate.ps1`; see the [PowerShell cheat sheet](../../systems/windows/powershell-and-winget-cheat-sheet.md).

## Workflow B: uv

`uv` creates environments, resolves dependencies, writes a lock file and runs commands. Commands below were run with uv 0.11 and behaved as described. Install it from the project's documentation, or with `pip install uv`.

**Project mode** (a `pyproject.toml` and a `uv.lock` managed for you):

```bash
uv init --name demo .            # create pyproject.toml, README.md, main.py
uv add requests                  # add a runtime dependency and update the lock
uv add --dev pytest              # add a development dependency (a dependency group)
uv sync                          # make .venv match the lock file exactly
uv run python main.py            # run inside the project environment
uv run pytest
uv tree --depth 1                # show direct dependencies
uv lock --upgrade-package requests   # upgrade one package
```

`uv.lock` is committed to Git so every machine resolves the same versions.

**pip-compatible mode** (works with an existing `requirements.txt` workflow):

```bash
uv venv .venv
source .venv/bin/activate
uv pip install -e ".[dev]"
uv pip compile requirements.in -o requirements.txt   # pin everything transitively
uv pip install -r requirements.txt
```

## Lock and pin dependencies

| Goal | pip workflow | uv project workflow |
| --- | --- | --- |
| Declare what you want | `requirements.in` or `[project.dependencies]` | `[project.dependencies]` |
| Record exact versions | `uv pip compile requirements.in -o requirements.txt` (or `pip-tools`) | `uv.lock` (automatic) |
| Reproduce | `pip install -r requirements.txt` | `uv sync` |
| Export for a tool that needs `requirements.txt` | `pip freeze` | `uv export --no-hashes > requirements.txt` |
| Check for known vulnerabilities | `pip-audit` | `pip-audit` on the exported file |

Update on a schedule and run the tests, rather than only when something breaks. Commit the lock or pinned file together with the code change that needed it. Do not commit `.venv/`.

## Build and publish a package

```bash
python -m pip install build
python -m build                  # creates dist/*.tar.gz and dist/*.whl
```

Before publishing, test the **wheel** in a clean environment, not your editable install:

```bash
python3 -m venv /tmp/check && /tmp/check/bin/python -m pip install dist/*.whl
/tmp/check/bin/demo
```

Publishing to a public index is permanent for a version number. Use the test index first, publish with a scoped API token or trusted publishing from CI, never commit the token, and bump the version for every upload. For private distribution, copy the wheel to the target and install it with `pip install demo_pkg-0.1.0-py3-none-any.whl`. For verifying delivered archives see [Release bundle verification](../../operations/deployment/verify-release-bundles.md). Automating builds in CI follows the pattern in the [GitHub Actions cheat sheet](../../git/github-actions/github-actions-cheat-sheet.md).

## Manage Python versions

| Tool | Command |
| --- | --- |
| uv | `uv python list`, `uv python install 3.12`, `uv venv --python 3.12` |
| pyenv | `pyenv install 3.12`, `pyenv local 3.12` |
| System packages | `sudo apt install python3.12 python3.12-venv` (availability depends on the release) |

Set `requires-python` to the oldest version you actually test. A virtual environment records the interpreter it was created with; recreate it after changing the version. Old machines may be limited to old Python versions; see [Flask vs Django on Windows 7 32-bit](../architecture/flask-vs-django-on-windows-7-32-bit.md).

## Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| `externally-managed-environment` error | The system Python is protected. Use a virtual environment instead of `--break-system-packages`. |
| `ModuleNotFoundError` after install | The package went into a different interpreter. Use `python -m pip`, and check `python -c "import sys; print(sys.executable)"`. |
| `No module named build` | `python -m pip install build` inside the active environment |
| Wheel has no files | Package discovery is wrong. Check `[tool.setuptools.packages.find]` and that `__init__.py` exists under `src/`. |
| Dependency conflict | Read which two requirements disagree, loosen one range, or upgrade the older package |
| Build works locally, fails in CI | CI has a different Python or lacks system libraries for a compiled dependency. Pin the Python version in the workflow. |
| Compiled package will not build | Prefer a release that ships a prebuilt wheel, or install the system development headers |

[References index](README.md) · [Software Design index](../README.md)
