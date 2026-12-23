# Shared guide sources and checks

## December 2026 reorganization

| Earlier material | Current home |
| --- | --- |
| Git export index and “Start Here” | [Git task index](Git/README.md) |
| Git setup, daily work, undo and recovery | [Daily work and recovery](Git/daily-work-and-recovery.md), [branch integration](Git/branches-and-conflicts.md#bring-a-reviewed-commit-onto-another-branch) |
| Git branches, merges and conflicts | [Branches and conflicts](Git/branches-and-conflicts.md) |
| Git ignores, attributes and repository cleanup | [Repository hygiene](Git/repository-hygiene.md) |
| Advanced Git and repository administration | [Git administration](Git/repository-administration.md), [worktrees](Git/daily-work-and-recovery.md#work-in-parallel-with-a-linked-worktree), [GitHub controls](Git/github-repository-and-ci.md), [multi-repository editor workspaces](IDE/git-in-vscode.md#multiple-repositories-in-vs-code) |
| Git in VS Code | [Git in VS Code](IDE/git-in-vscode.md) |
| GitHub collaboration and releases | [GitHub repository controls, collaboration and releases](Git/github-repository-and-ci.md) |
| October 2026 Quiz repository coordination notes | [Cross-repository coordination](Git/coordinating-multiple-repositories.md). The project checkouts retain their exact remotes and procedures. |
| History rewrites and secret cleanup | [History rewrites and secret cleanup](Git/history-rewrites-and-secret-cleanup.md) |
| Repository consolidation and history preservation | [Repository consolidation](Git/repository-consolidation.md) |
| Android version-support playbook | [Compatibility planning, runtime reference, and rollout guide](Android/Compatibility/README.md) |
| November Android workflow design reference | [Kit guides and catalog](Git/Workflows/Android/README.md#guides), including the [catalog design rationale](Git/Workflows/Android/guides/catalog-design.md) and [YAML patterns](Git/Workflows/Android/guides/yaml-patterns.md) |

The historical archive and workstation picker remain available through the [main index](README.md). The earlier Git export's navigation pointed to paths from a different library. Its procedures now link directly to their current destinations.

## Project and package sources

- The project scan read 1,306 Markdown files across Aqaqeer, Clinic, Lects, Mukhtabir, MultiCodex, Musajjil, ShiftReport, and the experiment folder. It included hidden instruction files and local handoff candidates. Individual guides cite the sources they use. Joplin was excluded. Six ShiftReport project-local directories returned permission errors during the initial scan. The follow-up review below covers them. Projects retain their exact commands, operating policy, results and private details.
- The MultiCodex README, synthetic verification record and launcher generator match their counterparts in the standalone project. The shared recipe needs its local generator. Lects and Musajjil share a byte-identical instruction file. The two Mukhtabir copies of its translation review reference are also byte-identical. The shared guides represent these sources without importing multiple copies.
- The [November memory notes](AI/Memory%20Notes/README.md) regroup the 40 Markdown files extracted from five memory archives. The [Design package](Design%20and%20Documents/Design%20Toolkit/README.md) has 11 extracted source files including the seven skill definitions and plugin metadata. The Markdown guides link to the extracted `SKILL.md` sources, with their references, helper scripts and metadata in the same folder structure.

## Verification for the initial editing pass

Checks completed on 6 December 2026.

- Checked 86 Markdown documents and 441 local link destinations, including heading fragments. The raw memory exports retain their original note syntax and are outside the current-guide link check. The 63 broken relative links from the superseded Git export were retired with those files. Checked whitespace on changed current guides.
- Matched all 23 major sections and 18 fenced examples from the Android compatibility playbook. Matched all 20 major sections and 11 fenced examples from the Android workflow design reference. Traced the old Git procedures and representative examples to the destinations above before retiring the 14 superseded Markdown files.
- Compared all 65 file entries extracted from the six ZIP and four `.skill` archives with the original member bytes before removing the containers. Verified extracted executable bits where the skill archives recorded them. Compared both separate skill recipe files with their originals. Verified the protected archive's nine files against the baseline and the six receipt entries against their recorded checksums. Verified the root picker file, Android kit templates and installer against the baseline.
- Checked syntax for 74 shell snippets, seven YAML snippets and three JSON snippets in the edited guides, plus the three extracted Python helpers and one shell helper. In a temporary Git checkout, ran four kit preview variants and an invalid workflow selection. Exercised the documented wrapper-checksum check with valid and malformed declarations, created and removed a linked worktree, and verified that unstaging preserved working edits.
- Compared surveyed project Markdown with its pre-edit file hashes. Android builds, hosted CI, deployment, device checks, browser/PDF rendering and other runtime examples were outside this documentation pass.

## Cross-project follow-up on 6 December 2026

| Reusable material | Canonical guide or tool |
| --- | --- |
| Pick exact committed source files for a local review packet | [Source packet procedure and CLI](Agent%20Workflows/source-review-packets.md) |
| Parse workflow YAML before applying repository policy | [Workflow YAML validation and shared loader](Git/Workflows/yaml-validation.md) |
| Verify delivered Linux and Windows archives and their provenance | [Release bundle verification](Operations/verify-release-bundles.md) |
| Coordinate schema, API and client revisions | [Client-server rollout](Operations/client-server-rollout.md) |
| Review isolated demos, legacy behavior and parity claims | [Isolated demos and parity](Verification%20and%20Recovery/isolated-demos-and-client-parity.md) |
| Diagnose generated Kotlin metadata, KSP and workspace caches | [Android build and cache troubleshooting](Android/build-cache-troubleshooting.md) |

Added workstation references in eleven project documents across Aqaqeer, Clinic, Lects, Mukhtabir, Musajjil, ShiftReport, MultiCodex and the ProjectsParser experiment. Clinic's frontend automation guide now points to the backend copy of the formerly byte-identical maintenance policy. Host paths in the project references are optional workstation reading. CI and application entry points continue to use the repositories' own files. The shared YAML loader is byte-identical to the three adopted copies, and prescribed changes can be reviewed in each adopting checkout.

Verified all 31 project reference targets and the Clinic maintenance heading. Checked the source-packet tool in a disposable Git repository with Unicode paths, committed-versus-working content, private or unsupported paths, output permissions and overwrite protection. Checked the shared YAML loader with typed booleans, a string `on` key, duplicate keys, invalid mapping keys and a non-mapping root.

## ShiftReport follow-up after access was restored

Verified that the six directories now belong to the workstation account and are accessible with mode `700`. Reviewed the six newly readable Markdown files, bringing the initial cross-project scan and this follow-up to 1,312 source Markdown files. One directory contained no Markdown.

- Used the feature comparison to expand the [legacy workbook review procedure](Verification%20and%20Recovery/isolated-demos-and-client-parity.md#compare-a-workbook-with-its-replacement). Both VBA extraction files remain with the project. Their contents differ byte-for-byte.
- Used three Flask verification records to expand the [live transport and cleanup procedure](Verification%20and%20Recovery/isolated-demos-and-client-parity.md#verify-live-transport-and-cleanup-independently). Kept the originals, exact test data and run details in ShiftReport. This follow-up reviewed reports and did not execute a live test.


## Technology export integration

All 237 Markdown files from the added `تقنيات` tree have a destination in this library. Eleven overlapping development notes are merged into ten current Android, operations, verification, agent workflow and document guides. The exact repeated portions of the frontend and backend review prompts have one shared home. The desktop-model guide points to the Huawei walkthrough for verbatim repeated details. The 62 card examples are indexed across four smaller files.

The root index leads to the current guides for AI and local models, Backend, Software Design, Android system images, Networking, Office and frontend material, Systems and Termux, Hardware, Tools, and Learning. Prompts remain in their original languages. Project-specific plans, extraction contracts, schemas and earlier indexes are available as [historical technology export records](guide-sources-and-checks.md#archive-integration).

### Technology export source limits

The earlier export linked to `.notes-organization` for its source snapshots, rename map, extraction coverage, cleanup record, plan and validation log. Those files were absent from the supplied folder. References to them now lead here. See the [historical project source report](guide-sources-and-checks.md#historical-project-extraction) for the observations that were supplied. The imported Git maps now point to the actual Git and IDE guides.

The OpenRouter example uses an environment variable for its credential. The original OpenRouter note and a local environment file are in the owner-only `Private Credentials` folder. The verification pass checked content mapping, fenced example preservation and local navigation. The imported commands, deployments, application builds and Joplin imports were outside its scope.

Verified all 236 mapped destinations are reachable from the main index. Checked 2,127 local destinations, including 1,140 Markdown fragments. All 62 card example anchors remain reachable. The updated OpenRouter shell and JavaScript examples passed syntax checks. The protected Aqaqeer archive and root VS Code picker were compared against the pre-integration bytes.

## Archive integration

The former topic indexes were consolidated into the main, Android, Operations, Design and Documents, and Tools indexes. The original technology library index described 195 notes, plus its topic indexes. Its Arabic and English material remains in the corresponding topic and project guides.

Retained project plans, schemas, extraction templates, tooling comparisons and historical workflow records are in [Project References](Project%20References/README.md). The [dated Aqaqeer extraction](Verification%20and%20Recovery/Reference%20Records.md) keeps all nine original files and their relative paths within the snapshot. Contemporary procedures are in the current topic guides.

### Supplied Git and Vue guides

The original Git guide map traced setup and daily work to the [daily and recovery guide](Git/daily-work-and-recovery.md), ignore templates to [repository hygiene](Git/repository-hygiene.md), integrations to [branches and conflicts](Git/branches-and-conflicts.md), repository administration to [Git administration](Git/repository-administration.md), collaboration to [GitHub repository controls](Git/github-repository-and-ci.md), and editor workflows to [Git in VS Code](IDE/git-in-vscode.md). Corrections to the earlier orphan-snapshot and ignore-rule claims live in the [history rewrite guide](Git/history-rewrites-and-secret-cleanup.md) and repository hygiene guide. The [ShiftReport record](Project%20References/ShiftReport/Git%20Workflow%20-%20Local%20Reference.md) retains project-specific history. The earlier editor did not check live project state or execute those instructions.

The supplied VueSPA note is represented in the [Vue design and delivery guide](Design%20and%20Documents/Frontend/Vue/Vue%20SPA%20-%20Design%20and%20Delivery.md) and the [design prompt](Agent%20Workflows/Prompts/%D8%A8%D8%B1%D9%85%D8%AC%D8%A9/Vue%20SPA%20Design%20-%20Prompt.md), including its reusable instructions and original metadata. The earlier report identified that prompt as byte-identical to the supplied `Skills/VueSPA skill.txt`. It was kept as reference material without installation or activation.

### Historical project extraction

The earlier export reported reading 134 eligible narrative project documents out of 1,724 candidates. It recorded one additional ShiftReport proposal and five changed documents reviewed before closing. It catalogued titles and notebook metadata from a 1,582-record Joplin backup. The report identified 157 technology notes, including 144 content duplicates with different display titles, nine reviewed deltas, one additional Excel note and three excluded migration or test-topic notes. It also recorded three additional technical notes outside that notebook. The earlier pass left wider personal and clinical backup content outside its review. These counts describe that source report.

The earlier source report recorded read-only extraction followed by authorized cleanup of three project guides. It retained project-specific rules and differentiated command behavior. Its separate machine-readable coverage, rename, log and validation files were absent from the technology export supplied here. The earlier documentation checks did not establish runtime behavior, builds, migrations, deployments or live Joplin results.

| Topic | Primary home |
| --- | --- |
| JDK/Gradle/SDK, caches, KSP, signing, devices, releases, native UI/offline | [Android development](Android/README.md) |
| Two Linux users, permissions, shell configuration and separate credentials | [Multiple accounts](Systems/Shared%20Administration/Multiple%20Linux%20Accounts.md) |
| Actual Mukhtabir / ShiftReport / Lects wrapper and signing differences | [Project tooling map](Project%20References/Shared%20Android%20Tooling.md) |
| Supplied VueSPA workflow and reusable original prompt | [Vue design and delivery](Design%20and%20Documents/Frontend/Vue/Vue%20SPA%20-%20Design%20and%20Delivery.md), [prompt](Agent%20Workflows/Prompts/%D8%A8%D8%B1%D9%85%D8%AC%D8%A9/Vue%20SPA%20Design%20-%20Prompt.md) |
| Shared UI owners, RTL, themes, async lifecycle, accessibility, print | [UI ownership](Design%20and%20Documents/Frontend/UI%20Ownership%20Themes%20and%20RTL.md) |
| Versioned transactions, receipts and uncertain outcomes | [Write recovery](Verification%20and%20Recovery/durable-writes-and-offline-recovery.md#source-versioned-writes-and-uncertain-outcomes) |
| Backup/restore, reviewed publication, jobs/notifications, imports, capacity | [Backend operations](Operations/README.md) |
| Accounts, permissions, sessions and private documents | [Security patterns](Backend/Security/Sessions%20Permissions%20and%20Private%20Storage.md) |
| Portable runtimes, proxy/SPA routing, cPanel and deployment | [Django/Vue hosting](Operations/Deployment%20Notes/Django%20and%20Vue%20-%20Portable%20Runtime%20and%20Hosting.md) |
| Arabic PDFs, immutable issued files and physical printing | [Document generation](Design%20and%20Documents/README.md) |
| Python desktop bundles, resources, platform keys and legacy OS limits | [Desktop applications](Operations/windows-packaging.md) |
| Event chronology, historical evidence and stable workspace identity | [Event time and state](Software%20Design/Architecture/Event%20Time%20and%20Historical%20State.md) |
| Git component consolidation and retained history | [Repository consolidation](Git/repository-consolidation.md) |
| Telegram bot IDs/topics and permissions | [Arabic setup guide](Networking/Telegram/Bot%20Setup%20-%20IDs%20Topics%20and%20Permissions.md) |
| Excel generation, compatibility and password-error diagnosis | [VBA guide](Design%20and%20Documents/Office/Excel%20VBA%20Generation%20and%20Compatibility.md) |
| External-drive UEFI boot diagnosis | [Portable Linux boot](Systems/Linux/Portable%20UEFI%20Linux%20-%20External%20Drive%20Boot.md) |
| Documentation structure, cross-client reviews and honest verification | [Documentation/evidence guide](Agent%20Workflows/instructions-and-handoffs.md#source-documentation-ownership-and-verification-evidence) |

This pass covered 50 files in the former `Archive` folder. It retired 11 obsolete navigation and integration documents after incorporating their routes and historical scope. It moved 30 project records and verified their fenced examples. It compared the nine dated Aqaqeer files byte-for-byte and confirmed all six receipt entries. These checks covered documentation, links and preserved source material. The dated publication helper and project commands were reviewed as references.

## Memory and skill organization

The 40 original memory notes from the five November exports are grouped into thirteen [owner-only source records](AI/Memory%20Notes/README.md). Each passage retains its exact source bytes and export identity. The group index routes reusable material to the current guides.

The generic package directories were retired. The [GitHub workflow review](Agent%20Workflows/github-workflow-review.md), [offline HTML-to-PDF workflow](Design%20and%20Documents/Offline%20HTML%20to%20PDF/SKILL.md), and [design toolkit](Design%20and%20Documents/Design%20Toolkit/README.md) keep the supporting references, helper scripts and plugin resources together. The A5 style, case formulation and Arabic oral practice sources are named for their use. The feature-selection skill was integrated into its [current guide](Design%20and%20Documents/feature-selection.md), with the bilingual introduction available beside it.

The grouped memory sources retain owner-only access. The 26 relocated package files retain their exact contents and executable bits; the 27th file, the feature-selection skill, is represented in its canonical guide and template. No skill was installed and no package helper was run.

## Reference expansion on 6 December 2026

Added 20 guides and cheat sheets, plus the [cheat sheet index](cheat-sheets.md). They were written from general tool knowledge, not extracted from the project sources above, and follow no project's private policy. New files use lowercase hyphenated names so their links need no escaping.

| Area | New guides |
| --- | --- |
| IDE | [Settings, tasks and launch](IDE/vscode-settings-tasks-and-launch.md), [shortcuts](IDE/vscode-shortcuts-and-productivity.md), [Python environments and testing](IDE/python-environments-and-testing-in-vscode.md), [Dev Containers and remote development](IDE/dev-containers-and-remote-development.md) |
| Git and GitHub | [Git cheat sheet](Git/git-cheat-sheet.md), [troubleshooting playbook](Git/git-troubleshooting-playbook.md), [commit messages and pull requests](Git/commit-messages-and-pull-requests.md), [GitHub Actions cheat sheet](Git/Workflows/github-actions-cheat-sheet.md) |
| Systems | [Linux command line](Systems/Linux/linux-command-line-cheat-sheet.md), [systemd](Systems/Linux/systemd-services-and-timers.md), [ufw](Systems/Linux/firewall-basics-with-ufw.md), [PowerShell and winget](Systems/Windows/powershell-and-winget-cheat-sheet.md) |
| Networking | [Troubleshooting toolkit](Networking/network-troubleshooting-toolkit.md), [DNS](Networking/dns-basics-and-troubleshooting.md) |
| Backend and operations | [HTTP API checklist](Backend/APIs/http-api-design-checklist.md), [SQL indexing and migrations](Backend/Databases/sql-indexing-and-migrations-cheat-sheet.md), [pytest for Django and Flask](Backend/testing-django-and-flask-with-pytest.md), [Docker and Compose](Operations/docker-and-compose-essentials.md), [logging and monitoring](Operations/logging-and-monitoring-basics.md) |
| Android | [ADB and Gradle cheat sheet](Android/adb-and-gradle-cheat-sheet.md) |

Indexes updated: root, Git, Git workflows, IDE, Systems, Linux, Windows, Backend, APIs, Databases, Operations, Networking and Android. The IDE and Systems indexes now use task tables. No existing guide, dated record, receipt, helper, `Private Credentials` file or the root VS Code picker was modified.

Checks completed:

- Resolved 169 relative link targets used by the new guides and edited indexes against the library's file listing; none were missing. This was a check of the targets listed for each file, not an automated crawl of every link and heading fragment. Heading fragments were not machine-checked.
- Parsed the GitHub Actions workflow snippets, the Compose file, the task and dev container JSON, the TOML configuration and the Django logging dictionary. Ran `bash -n` on the health-check script and executed the sample pytest file (five tests passed).
- Not executed: Docker builds, systemd units, ufw rules, ADB and Gradle commands, VS Code configurations, database statements and Windows commands. Treat these as reference examples to confirm on the target system. Version tags such as `actions/checkout@v4` should be checked against current releases before use.

## Second reference expansion on 6 and 7 December 2026

Added 26 files, written from general tool knowledge and not extracted from the project sources above.

| Area | New files |
| --- | --- |
| Guides | [Python packaging and tooling](Software%20Design/References/python-packaging-and-tooling.md), [Node and frontend tooling](Design%20and%20Documents/Frontend/node-and-frontend-tooling.md), [server hardening](Operations/server-hardening-checklist.md), [secrets management](Operations/secrets-management.md), [backup strategy and restore](Operations/backup-strategy-and-restore.md), [new Linux server checklist](Operations/new-linux-server-checklist.md), [new project repository checklist](Git/new-project-repository-checklist.md) |
| Navigation | [Symptom index](symptom-index.md), [glossary](glossary.md), [learning paths](learning-paths.md), [Arabic quick start](Learning/arabic-quick-start.md) |
| Templates | [Eleven files](Tools/Templates/README.md): README, systemd service, backup service, timer and script, Compose, Nginx, logrotate, workflow, pull request template and environment example |
| Maintenance | [Link checker, snippet checker, README](Tools/Maintenance/README.md) and the [review schedule](Tools/Maintenance/review-schedule.md) |

Indexes updated: root, cheat sheets, Git, Operations, Backend, Linux, Windows, Networking, Learning, Tools, Frontend, Software Design and its References. The Backend, Linux, Windows and Networking indexes gained a task table above their existing lists, and no existing link was removed. No existing guide, dated record, receipt, helper, `Private Credentials` file or the root VS Code picker was modified.

Checks completed:

- Confirmed that 88 existing link targets and the 47 new files used by this round's pages exist. Heading anchors were not machine-checked, so run the link checker once on the library.
- Ran `check_links.py` and `check_snippets.py` against a synthetic folder with seeded errors. The link checker reported every seeded broken file, anchor, reference, absolute path and whitespace problem and accepted every valid link form. The snippet checker reported all five seeded syntax errors and honored the skip marker. **Neither script has been run on this library.**
- Ran the packaging and Node examples in a scratch directory with `uv` 0.11.32, `build`, npm 10.9.9 and Vitest 5.1.2: project creation, `uv add`, `uv sync`, `uv run`, `uv tree`, `uv export`, `uv pip compile`, building a wheel and source archive, and a passing Vitest test. `pnpm` was only version-checked.
- Checked the templates. `systemd-analyze verify` accepted the unit files and timer apart from reporting the placeholder executables as missing; `systemd-analyze calendar` accepted the timer expression; `docker compose config -q` passed on the Compose file with empty stand-in `.env` and secret files; both YAML files parsed with PyYAML; `bash -n` and ShellCheck 0.11.0 passed on the backup script; actionlint passed on the workflow in a temporary Git repository.
- Not checked: `nginx -t` and `logrotate --debug` (neither tool was available), what the backup script does against a real PostgreSQL database, whether any unit starts, Docker image builds, `npm create` scaffolding, ESLint and Prettier commands, `uv python install`, publishing, and every Windows, Android and network command in the earlier guides. Version tags and image tags remain examples to confirm against current releases.

## First checker run on the library, 8 December 2026

Both scripts were run from the library root, excluding `AI/Memory Notes/Source Records`, `Private Credentials` and `_resources`.

- `check_links.py`: 394 Markdown files and 2996 local links, 0 problems. This supersedes the notes above that heading anchors were not machine-checked. The first run reported 1 problem, a false positive on a PowerShell line starting `[Convert]::`, fixed in the checker.
- `check_snippets.py`: 1183 fenced blocks checked (881 bash, 34 ini, 26 json, 2 jsonc, 205 python, 4 toml, 31 yaml), 0 failed. The first run flagged 71. Most were checker faults (fences indented inside list items, headerless ini fragments, `<placeholder>` text), fixed in the checker. Sixteen were real findings: four fenced blocks were relabelled, a missing comma, a missing `pass`, one unquoted `let` expression and two unterminated `if` examples were corrected, and eight blocks that are not plain shell or Python (Colab notebook cells, an env example with a quoted placeholder, an abbreviated JSON sketch, a shell-and-REPL mix) got a `snippet-check: skip` marker.
- These are syntax checks only. They do not show that any command works. Edited older files: the AI certainty guide, the Django complex-logic guide, the Flask offline quiz guide, the cPanel and nginx deployment notes, the Bash scripting guide, the clinical JSON schemas and the MariaDB migration notes.
