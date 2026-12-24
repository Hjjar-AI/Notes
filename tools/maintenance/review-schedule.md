# Review schedule

Some guides describe things that change on a schedule you do not control: action versions, image tags, generator prompts, installer behavior, vendor defaults. This table says what to re-check and how often. It covers only the guides added in the December 2026 reference expansion; older project guides keep their own dates and sources.

"Written" is the date the guide was drafted. None of these has yet been reviewed against the vendor's current documentation, so the first review is due now for anything you plan to rely on. After a review, change the "Last reviewed" cell.

| Guide | What goes stale | Re-check | Every | Written | Last reviewed |
| --- | --- | --- | --- | --- | --- |
| [GitHub Actions cheat sheet](../../git/github-actions/github-actions-cheat-sheet.md) | Action versions (`checkout`, `setup-python`, `cache`, `upload-artifact`), runner labels, cache and artifact behavior | Latest major versions in each action's repository; GitHub's current docs on runners and permissions | 6 months | 2026-12-06 | not yet |
| [CI template](../templates/ci.yml) | Same action versions | Same as above | 6 months | 2026-12-07 | not yet |
| [Docker and Compose essentials](../../operations/deployment/docker-and-compose-essentials.md) and [compose template](../templates/compose.yaml) | Image tags (`python:3.12-slim`, `postgres:16`), Compose file keys, `docker system prune` wording | Supported image versions; `docker compose config` on the template | 6 months | 2026-12-06 | not yet |
| [Python packaging and tooling](../../software-design/references/python-packaging-and-tooling.md) | `uv` commands and flags, build backends, Python versions and `externally-managed-environment` behavior | Run the commands in a clean directory with current `uv` | 6 months | 2026-12-07 | not yet |
| [Node and frontend tooling](../../frontend/node-and-frontend-tooling.md) | Node LTS line, Vite/ESLint/Vitest options, `npm create` prompts | Scaffold and test a throwaway project | 6 months | 2026-12-07 | not yet |
| [Dev Containers and remote development](../../ide/dev-containers-and-remote-development.md) | Base image tags, feature identifiers, extension names | Open a sample project in a container | 6 months | 2026-12-06 | not yet |
| [VS Code settings, tasks and launch](../../ide/vscode-settings-tasks-and-launch.md) and [shortcuts](../../ide/vscode-shortcuts-and-productivity.md) | Debugger type names, setting keys, default shortcuts | VS Code release notes; try each configuration | 12 months | 2026-12-06 | not yet |
| [Python environments and testing in VS Code](../../ide/python-environments-and-testing-in-vscode.md) | Extension names and setting keys, Ruff configuration | Ruff and Python extension documentation | 12 months | 2026-12-06 | not yet |
| [PowerShell and winget cheat sheet](../../systems/windows/powershell-and-winget-cheat-sheet.md) | `winget` availability and package IDs, PowerShell 7 defaults | Run on a current Windows 11 and Windows 10 machine | 12 months | 2026-12-06 | not yet |
| [Server hardening checklist](../../operations/server-administration/server-hardening-checklist.md) | OpenSSH defaults, unattended-upgrades package behavior, supported OS releases | Current Ubuntu LTS documentation; `sshd -T` on a fresh install | 12 months | 2026-12-07 | not yet |
| [New Linux server checklist](../../operations/server-administration/new-linux-server-checklist.md) | Package names, Python and PostgreSQL versions | Build a throwaway server from it | 12 months | 2026-12-07 | not yet |
| [Secrets management](../../operations/server-administration/secrets-management.md) | Scanner tool names, GitHub secret scanning and OIDC features | GitHub documentation | 12 months | 2026-12-07 | not yet |
| [Backup strategy and restore](../../operations/server-administration/backup-strategy-and-restore.md) | `restic` and `borg` commands, PostgreSQL major versions | Run the examples against test data | 12 months | 2026-12-07 | not yet |
| [systemd services and timers](../../systems/linux/systemd-services-and-timers.md) and [ufw](../../systems/linux/firewall-basics-with-ufw.md) | Rare; directive names and `ufw` profile names | Test on the current Ubuntu LTS | 24 months | 2026-12-06 | not yet |
| [Android ADB and Gradle cheat sheet](../../android/build-and-toolchains/adb-and-gradle-cheat-sheet.md) | Gradle task names, JDK and Android Gradle Plugin compatibility, wireless pairing steps | Android developer documentation; a current sample build | 12 months | 2026-12-06 | not yet |
| [Git cheat sheet](../../git/git-cheat-sheet.md), [playbook](../../git/git-troubleshooting-playbook.md) and [PR guide](../../git/commit-messages-and-pull-requests.md) | Rare; GitHub merge options and limits (for example the 100 MB file limit) | GitHub documentation | 24 months | 2026-12-06 | not yet |
| [SQL indexing and migrations](../../backend/databases/sql-indexing-and-migrations-cheat-sheet.md), [API checklist](../../backend/apis/http-api-design-checklist.md), [pytest guide](../../backend/testing/testing-django-and-flask-with-pytest.md) | Django and pytest-django options, PostgreSQL features | Django release notes; run the examples | 12 months | 2026-12-06 | not yet |
| [Network troubleshooting](../../networking/network-troubleshooting-toolkit.md), [DNS](../../networking/dns-basics-and-troubleshooting.md), [Linux cheat sheet](../../systems/linux/linux-command-line-cheat-sheet.md) | Rare; tool defaults such as `resolvectl` | Spot-check on a current distribution | 24 months | 2026-12-06 | not yet |

## How to run a review

1. Pick the due rows and work through the "Re-check" column on a disposable machine or folder.
2. Fix the guide, keeping the examples synthetic.
3. Run [`check_links.py` and `check_snippets.py`](README.md) so the edit did not break navigation or syntax.
4. Update the "Last reviewed" cell and add a line to the [verification record](../../library/guide-sources-and-checks.md) saying what you ran and what you did not.

[Maintenance tools](README.md) · [Tools index](../README.md)
