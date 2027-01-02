# New project repository checklist

Set up a repository so it is reproducible, reviewable and safe from the first commit. Work through the sections in order, then keep the result as a template for the next project. Commands assume a Python project; adjust the toolchain parts for Node or Android.

- [Create the repository](#create-the-repository)
- [Essential files](#essential-files)
- [Development environment](#development-environment)
- [Quality gates](#quality-gates)
- [Continuous integration](#continuous-integration)
- [GitHub settings](#github-settings)
- [Safety](#safety)
- [Definition of ready](#definition-of-ready)

## Create the repository

```bash
mkdir my-project && cd my-project
git init -b main
git config user.name        # confirm identity before the first commit
git config user.email
```

Decide the remote, visibility and owner. Create it on GitHub **without** adding files there if you already have local files, then:

```bash
git remote add origin git@github.com:OWNER/REPO.git
git push -u origin main
```

Identity and authentication are covered in [Daily Git work and recovery](daily-work-and-recovery.md#identity-and-authentication).

## Essential files

| File | Purpose |
| --- | --- |
| `README.md` | What it is, how to install, run, test and deploy. Test the instructions on a clean checkout. |
| `.gitignore` | Keeps environments, build output, editor files and secrets out. See [Repository hygiene](repository-hygiene.md). |
| `.gitattributes` | Line-ending and diff rules, so Windows and Linux contributors do not produce noisy diffs |
| `LICENSE` | Terms of use, or a note that the repository is private and unlicensed |
| `pyproject.toml` | Dependencies and tool settings: [Python packaging and tooling](../software-design/references/python-packaging-and-tooling.md) |
| `.env.example` | Names of required variables with synthetic values: [Secrets management](../operations/server-administration/secrets-management.md#local-development) |
| `.editorconfig` | Indentation and final-newline rules shared across editors |
| `AGENTS.md` or `CONTRIBUTING.md` | Conventions for contributors, including coding assistants: [Agent workflows](../agent-workflows/README.md) |
| `.github/pull_request_template.md` | Prompts for verification and risk: [Commit messages and pull requests](commit-messages-and-pull-requests.md#open-a-pull-request) |
| `.github/dependabot.yml` | Scheduled dependency update pull requests |

A starting `.gitignore` for Python:

```gitignore
.venv/
__pycache__/
*.pyc
.pytest_cache/
.ruff_cache/
dist/
build/
*.egg-info/
.env
*.sqlite3
.vscode/*
!.vscode/settings.json
!.vscode/tasks.json
!.vscode/launch.json
!.vscode/extensions.json
```

An `.editorconfig`:

```ini
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true
indent_style = space
indent_size = 4

[*.{yml,yaml,json,js,ts,vue}]
indent_size = 2
```

A `.gitattributes` that normalizes text files:

```gitattributes
* text=auto
*.sh text eol=lf
*.bat text eol=crlf
*.png binary
*.jpg binary
```

## Development environment

- [ ] Create the virtual environment and install: [Python environments and testing in VS Code](../ide/python-environments-and-testing-in-vscode.md).
- [ ] Commit `.vscode/` files that are project conventions: [Settings, tasks and launch](../ide/vscode-settings-tasks-and-launch.md#what-to-commit-and-what-to-keep-private).
- [ ] Add a dev container only if people or CI need an exact environment: [Dev Containers](../ide/dev-containers-and-remote-development.md).
- [ ] Record the required language versions in the project file and the README.

## Quality gates

| Gate | Command |
| --- | --- |
| Lint | `ruff check .` |
| Format check | `ruff format --check .` |
| Tests | `python -m pytest -q` |
| Type check (optional) | `mypy src` or `pyright` |
| Dependency audit | `pip-audit` |

Write a first failing-then-passing test early, so the test setup exists before the code grows: [Testing Django and Flask with pytest](../backend/testing/testing-django-and-flask-with-pytest.md). Optionally run the same checks locally before each commit with the `pre-commit` tool and a `.pre-commit-config.yaml`, and include a secret scanner there.

## Continuous integration

Add `.github/workflows/ci.yml` running lint and tests on pull requests and pushes to `main`, with `permissions: contents: read`. A working starting point is the [minimal workflow](github-actions/github-actions-cheat-sheet.md#minimal-workflow). Validate workflow syntax before pushing: [Workflow YAML validation](github-actions/yaml-validation.md). Audit privileges, pinned actions and required checks with the [GitHub workflow review](../agent-workflows/github-workflow-review/SKILL.md).

## GitHub settings

- [ ] Protect `main`: require pull requests and the CI check, and block force pushes. See [GitHub repository controls](github-repository-and-ci.md).
- [ ] Choose allowed merge methods and enable automatic deletion of merged branches: [Choose a merge method](commit-messages-and-pull-requests.md#choose-a-merge-method).
- [ ] Add a `CODEOWNERS` file for sensitive paths. An example is in the Android kit's [snippets](github-actions/android-kit/snippets/CODEOWNERS.example).
- [ ] Enable secret scanning, push protection and Dependabot alerts where available.
- [ ] Add secrets to the repository or environment settings, never to files.

## Safety

- [ ] No secrets, personal data, real records or private keys in the first commit. Review `git status` and `git diff --staged` before committing.
- [ ] Use synthetic data in tests and examples.
- [ ] Decide where exact commands, credentials and run results will live, and keep them with the project rather than in shared notes.
- [ ] If anything sensitive was committed, treat it as exposed: [History rewrites and secret cleanup](history-rewrites-and-secret-cleanup.md).

## Definition of ready

A new contributor can clone the repository, follow the README, run the tests and see them pass without asking anyone. CI is green on `main`, `main` is protected, and the first pull request used the template. [Git index](README.md) · [Cheat sheet](git-cheat-sheet.md)
