# Shared guide sources and checks

## December 2026 reorganization

| Earlier material | Current home |
| --- | --- |
| Git export index and “Start Here” | [Git task index](../git/README.md) |
| Git setup, daily work, undo and recovery | [Daily work and recovery](../git/daily-work-and-recovery.md), [branch integration](../git/branches-and-conflicts.md#bring-a-reviewed-commit-onto-another-branch) |
| Git branches, merges and conflicts | [Branches and conflicts](../git/branches-and-conflicts.md) |
| Git ignores, attributes and repository cleanup | [Repository hygiene](../git/repository-hygiene.md) |
| Advanced Git and repository administration | [Git administration](../git/repository-administration.md), [worktrees](../git/daily-work-and-recovery.md#work-in-parallel-with-a-linked-worktree), [GitHub controls](../git/github-repository-and-ci.md), [multi-repository editor workspaces](../ide/git-in-vscode.md#multiple-repositories-in-vs-code) |
| Git in VS Code | [Git in VS Code](../ide/git-in-vscode.md) |
| GitHub collaboration and releases | [GitHub repository controls, collaboration and releases](../git/github-repository-and-ci.md) |
| October 2026 Quiz repository coordination notes | [Cross-repository coordination](../git/coordinating-multiple-repositories.md). The project checkouts retain their exact remotes and procedures. |
| History rewrites and secret cleanup | [History rewrites and secret cleanup](../git/history-rewrites-and-secret-cleanup.md) |
| Repository consolidation and history preservation | [Repository consolidation](../git/repository-consolidation.md) |
| Android version-support playbook | [Compatibility planning, runtime reference, and rollout guide](../android/compatibility/README.md) |
| November Android workflow design reference | [Kit guides and catalog](../git/github-actions/android-kit/README.md#guides), including the [catalog design rationale](../git/github-actions/android-kit/guides/catalog-design.md) and [YAML patterns](../git/github-actions/android-kit/guides/yaml-patterns.md) |

The historical archive and workstation picker remain available through the [main index](../README.md). The earlier Git export's navigation pointed to paths from a different library. Its procedures now link directly to their current destinations.

## Project and package sources

- The project scan read 1,306 Markdown files across Aqaqeer, Clinic, Lects, Mukhtabir, MultiCodex, Musajjil, ShiftReport, and the experiment folder. It included hidden instruction files and local handoff candidates. Individual guides cite the sources they use. Joplin was excluded. Six ShiftReport project-local directories returned permission errors during the initial scan. The follow-up review below covers them. Projects retain their exact commands, operating policy, results and private details.
- The MultiCodex README, synthetic verification record and launcher generator match their counterparts in the standalone project. The shared recipe needs its local generator. Lects and Musajjil share a byte-identical instruction file. The two Mukhtabir copies of its translation review reference are also byte-identical. The shared guides represent these sources without importing multiple copies.
- The November memory notes (since distributed into topic and project guides) regroup the 40 Markdown files extracted from five memory archives. The [Design package](../design-and-documents/design-toolkit/README.md) has 11 extracted source files including the seven skill definitions and plugin metadata. The Markdown guides link to the extracted `SKILL.md` sources, with their references, helper scripts and metadata in the same folder structure.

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
| Pick exact committed source files for a local review packet | [Source packet procedure and CLI](../agent-workflows/source-review-packets.md) |
| Parse workflow YAML before applying repository policy | [Workflow YAML validation and shared loader](../git/github-actions/yaml-validation.md) |
| Verify delivered Linux and Windows archives and their provenance | [Release bundle verification](../operations/deployment/verify-release-bundles.md) |
| Coordinate schema, API and client revisions | [Client-server rollout](../operations/deployment/client-server-rollout.md) |
| Review isolated demos, legacy behavior and parity claims | [Isolated demos and parity](../verification-and-recovery/isolated-demos-and-client-parity.md) |
| Diagnose generated Kotlin metadata, KSP and workspace caches | [Android build and cache troubleshooting](../android/build-and-toolchains/build-cache-troubleshooting.md) |

Added workstation references in eleven project documents across Aqaqeer, Clinic, Lects, Mukhtabir, Musajjil, ShiftReport, MultiCodex and the ProjectsParser experiment. Clinic's frontend automation guide now points to the backend copy of the formerly byte-identical maintenance policy. Host paths in the project references are optional workstation reading. CI and application entry points continue to use the repositories' own files. The shared YAML loader is byte-identical to the three adopted copies, and prescribed changes can be reviewed in each adopting checkout.

Verified all 31 project reference targets and the Clinic maintenance heading. Checked the source-packet tool in a disposable Git repository with Unicode paths, committed-versus-working content, private or unsupported paths, output permissions and overwrite protection. Checked the shared YAML loader with typed booleans, a string `on` key, duplicate keys, invalid mapping keys and a non-mapping root.

## ShiftReport follow-up after access was restored

Verified that the six directories now belong to the workstation account and are accessible with mode `700`. Reviewed the six newly readable Markdown files, bringing the initial cross-project scan and this follow-up to 1,312 source Markdown files. One directory contained no Markdown.

- Used the feature comparison to expand the [legacy workbook review procedure](../verification-and-recovery/isolated-demos-and-client-parity.md#compare-a-workbook-with-its-replacement). Both VBA extraction files remain with the project. Their contents differ byte-for-byte.
- Used three Flask verification records to expand the [live transport and cleanup procedure](../verification-and-recovery/isolated-demos-and-client-parity.md#verify-live-transport-and-cleanup-independently). Kept the originals, exact test data and run details in ShiftReport. This follow-up reviewed reports and did not execute a live test.


## Technology export integration

All 237 Markdown files from the added `تقنيات` tree have a destination in this library. Eleven overlapping development notes are merged into ten current Android, operations, verification, agent workflow and document guides. The exact repeated portions of the frontend and backend review prompts have one shared home. The desktop-model guide points to the Huawei walkthrough for verbatim repeated details. The 62 card examples are indexed across four smaller files.

The root index leads to the current guides for AI and local models, Backend, Software Design, Android system images, Networking, Office and frontend material, Systems and Termux, Hardware, Tools, and Learning. Prompts remain in their original languages. Project-specific plans, extraction contracts, schemas and earlier indexes are available as [historical technology export records](guide-sources-and-checks.md#archive-integration).

### Technology export source limits

The earlier export linked to `.notes-organization` for its source snapshots, rename map, extraction coverage, cleanup record, plan and validation log. Those files were absent from the supplied folder. References to them now lead here. See the [historical project source report](guide-sources-and-checks.md#historical-project-extraction) for the observations that were supplied. The imported Git maps now point to the actual Git and IDE guides.

The OpenRouter example uses an environment variable for its credential. The original OpenRouter note and a local environment file are in the owner-only `Private Credentials` folder. The verification pass checked content mapping, fenced example preservation and local navigation. The imported commands, deployments, application builds and Joplin imports were outside its scope.

Verified all 236 mapped destinations are reachable from the main index. Checked 2,127 local destinations, including 1,140 Markdown fragments. All 62 card example anchors remain reachable. The updated OpenRouter shell and JavaScript examples passed syntax checks. The protected Aqaqeer archive and root VS Code picker were compared against the pre-integration bytes.

## Archive integration

The former topic indexes were consolidated into the main, Android, Operations, Design and Documents, and Tools indexes. The original technology library index described 195 notes, plus its topic indexes. Its Arabic and English material remains in the corresponding topic and project guides.

Retained project plans, schemas, extraction templates, tooling comparisons and historical workflow records are in [Project References](../projects/README.md). The dated Aqaqeer extraction (since removed; Git history keeps it) kept all nine original files and their relative paths within the snapshot. Contemporary procedures are in the current topic guides.

### Supplied Git and Vue guides

The original Git guide map traced setup and daily work to the [daily and recovery guide](../git/daily-work-and-recovery.md), ignore templates to [repository hygiene](../git/repository-hygiene.md), integrations to [branches and conflicts](../git/branches-and-conflicts.md), repository administration to [Git administration](../git/repository-administration.md), collaboration to [GitHub repository controls](../git/github-repository-and-ci.md), and editor workflows to [Git in VS Code](../ide/git-in-vscode.md). Corrections to the earlier orphan-snapshot and ignore-rule claims live in the [history rewrite guide](../git/history-rewrites-and-secret-cleanup.md) and repository hygiene guide. The ShiftReport record is now a generic [publication checklist](../git/safe-publication-checklist.md). The earlier editor did not check live project state or execute those instructions.

The supplied VueSPA note is represented in the [Vue design and delivery guide](../frontend/vue/vue-spa-design-and-delivery.md) and the [design prompt](../agent-workflows/prompts/programming/vue-spa-design-prompt.md), including its reusable instructions and original metadata. The earlier report identified that prompt as byte-identical to the supplied `Skills/VueSPA skill.txt`. It was kept as reference material without installation or activation.

### Historical project extraction

The earlier export reported reading 134 eligible narrative project documents out of 1,724 candidates. It recorded one additional ShiftReport proposal and five changed documents reviewed before closing. It catalogued titles and notebook metadata from a 1,582-record Joplin backup. The report identified 157 technology notes, including 144 content duplicates with different display titles, nine reviewed deltas, one additional Excel note and three excluded migration or test-topic notes. It also recorded three additional technical notes outside that notebook. The earlier pass left wider personal and clinical backup content outside its review. These counts describe that source report.

The earlier source report recorded read-only extraction followed by authorized cleanup of three project guides. It retained project-specific rules and differentiated command behavior. Its separate machine-readable coverage, rename, log and validation files were absent from the technology export supplied here. The earlier documentation checks did not establish runtime behavior, builds, migrations, deployments or live Joplin results.

| Topic | Primary home |
| --- | --- |
| JDK/Gradle/SDK, caches, KSP, signing, devices, releases, native UI/offline | [Android development](../android/README.md) |
| Two Linux users, permissions, shell configuration and separate credentials | [Multiple accounts](../systems/shared-administration/multiple-linux-accounts.md) |
| Actual Mukhtabir / ShiftReport / Lects wrapper and signing differences | [Build wrapper controls](../android/build-and-toolchains/project-build-wrapper-controls.md) |
| Supplied VueSPA workflow and reusable original prompt | [Vue design and delivery](../frontend/vue/vue-spa-design-and-delivery.md), [prompt](../agent-workflows/prompts/programming/vue-spa-design-prompt.md) |
| Shared UI owners, RTL, themes, async lifecycle, accessibility, print | [UI ownership](../frontend/ui-ownership-themes-and-rtl.md) |
| Versioned transactions, receipts and uncertain outcomes | [Write recovery](../verification-and-recovery/durable-writes-and-offline-recovery.md#source-versioned-writes-and-uncertain-outcomes) |
| Backup/restore, reviewed publication, jobs/notifications, imports, capacity | [Backend operations](../operations/README.md) |
| Accounts, permissions, sessions and private documents | [Security patterns](../backend/security/sessions-permissions-and-private-storage.md) |
| Portable runtimes, proxy/SPA routing, cPanel and deployment | [Django/Vue hosting](../operations/deployment/django-and-vue-portable-runtime-and-hosting.md) |
| Arabic PDFs, immutable issued files and physical printing | [Document generation](../design-and-documents/README.md) |
| Python desktop bundles, resources, platform keys and legacy OS limits | [Desktop applications](../operations/deployment/windows-packaging.md) |
| Event chronology, historical evidence and stable workspace identity | [Event time and state](../software-design/architecture/event-time-and-historical-state.md) |
| Git component consolidation and retained history | [Repository consolidation](../git/repository-consolidation.md) |
| Telegram bot IDs/topics and permissions | [Arabic setup guide](../networking/telegram/bot-setup-ids-topics-and-permissions.md) |
| Excel generation, compatibility and password-error diagnosis | [VBA guide](../design-and-documents/office/excel-vba-generation-and-compatibility.md) |
| External-drive UEFI boot diagnosis | [Portable Linux boot](../systems/linux/portable-uefi-linux-external-drive-boot.md) |
| Documentation structure, cross-client reviews and honest verification | [Documentation/evidence guide](../agent-workflows/instructions-and-handoffs.md#source-documentation-ownership-and-verification-evidence) |

This pass covered 50 files in the former `Archive` folder. It retired 11 obsolete navigation and integration documents after incorporating their routes and historical scope. It moved 30 project records and verified their fenced examples. It compared the nine dated Aqaqeer files byte-for-byte and confirmed all six receipt entries. These checks covered documentation, links and preserved source material. The dated publication helper and project commands were reviewed as references.

## Memory and skill organization

The 40 original memory notes from the five November exports are grouped into thirteen owner-only source records (since distributed into topic and project guides). Each passage retains its exact source bytes and export identity. The group index routes reusable material to the current guides.

The generic package directories were retired. The [GitHub workflow review](../agent-workflows/github-workflow-review/SKILL.md), [offline HTML-to-PDF workflow](../design-and-documents/offline-html-to-pdf/SKILL.md), and [design toolkit](../design-and-documents/design-toolkit/README.md) keep the supporting references, helper scripts and plugin resources together. The A5 style, case formulation and Arabic oral practice sources are named for their use. The feature-selection skill was integrated into its [current guide](../design-and-documents/feature-selection-process.md), with the bilingual introduction available beside it.

The grouped memory sources retain owner-only access. The 26 relocated package files retain their exact contents and executable bits; the 27th file, the feature-selection skill, is represented in its canonical guide and template. No skill was installed and no package helper was run.

## Reference expansion on 6 December 2026

Added 20 guides and cheat sheets, plus the [cheat sheet index](cheat-sheets.md). They were written from general tool knowledge, not extracted from the project sources above, and follow no project's private policy. New files use lowercase hyphenated names so their links need no escaping.

| Area | New guides |
| --- | --- |
| IDE | [Settings, tasks and launch](../ide/vscode-settings-tasks-and-launch.md), [shortcuts](../ide/vscode-shortcuts-and-productivity.md), [Python environments and testing](../ide/python-environments-and-testing-in-vscode.md), [Dev Containers and remote development](../ide/dev-containers-and-remote-development.md) |
| Git and GitHub | [Git cheat sheet](../git/git-cheat-sheet.md), [troubleshooting playbook](../git/git-troubleshooting-playbook.md), [commit messages and pull requests](../git/commit-messages-and-pull-requests.md), [GitHub Actions cheat sheet](../git/github-actions/github-actions-cheat-sheet.md) |
| Systems | [Linux command line](../systems/linux/linux-command-line-cheat-sheet.md), [systemd](../systems/linux/systemd-services-and-timers.md), [ufw](../systems/linux/firewall-basics-with-ufw.md), [PowerShell and winget](../systems/windows/powershell-and-winget-cheat-sheet.md) |
| Networking | [Troubleshooting toolkit](../networking/network-troubleshooting-toolkit.md), [DNS](../networking/dns-basics-and-troubleshooting.md) |
| Backend and operations | [HTTP API checklist](../backend/apis/http-api-design-checklist.md), [SQL indexing and migrations](../backend/databases/sql-indexing-and-migrations-cheat-sheet.md), [pytest for Django and Flask](../backend/testing/testing-django-and-flask-with-pytest.md), [Docker and Compose](../operations/deployment/docker-and-compose-essentials.md), [logging and monitoring](../operations/server-administration/logging-and-monitoring-basics.md) |
| Android | [ADB and Gradle cheat sheet](../android/build-and-toolchains/adb-and-gradle-cheat-sheet.md) |

Indexes updated: root, Git, Git workflows, IDE, Systems, Linux, Windows, Backend, APIs, Databases, Operations, Networking and Android. The IDE and Systems indexes now use task tables. No existing guide, dated record, receipt, helper, `Private Credentials` file or the root VS Code picker was modified.

Checks completed:

- Resolved 169 relative link targets used by the new guides and edited indexes against the library's file listing; none were missing. This was a check of the targets listed for each file, not an automated crawl of every link and heading fragment. Heading fragments were not machine-checked.
- Parsed the GitHub Actions workflow snippets, the Compose file, the task and dev container JSON, the TOML configuration and the Django logging dictionary. Ran `bash -n` on the health-check script and executed the sample pytest file (five tests passed).
- Not executed: Docker builds, systemd units, ufw rules, ADB and Gradle commands, VS Code configurations, database statements and Windows commands. Treat these as reference examples to confirm on the target system. Version tags such as `actions/checkout@v4` should be checked against current releases before use.

## Second reference expansion on 6 and 7 December 2026

Added 26 files, written from general tool knowledge and not extracted from the project sources above.

| Area | New files |
| --- | --- |
| Guides | [Python packaging and tooling](../software-design/references/python-packaging-and-tooling.md), [Node and frontend tooling](../frontend/node-and-frontend-tooling.md), [server hardening](../operations/server-administration/server-hardening-checklist.md), [secrets management](../operations/server-administration/secrets-management.md), [backup strategy and restore](../operations/server-administration/backup-strategy-and-restore.md), [new Linux server checklist](../operations/server-administration/new-linux-server-checklist.md), [new project repository checklist](../git/new-project-repository-checklist.md) |
| Navigation | [Symptom index](symptom-index.md), [glossary](glossary.md), [learning paths](learning-paths.md), [Arabic quick start](../learning/arabic-quick-start.md) |
| Templates | [Eleven files](../tools/templates/README.md): README, systemd service, backup service, timer and script, Compose, Nginx, logrotate, workflow, pull request template and environment example |
| Maintenance | [Link checker, snippet checker, README](../tools/maintenance/README.md) and the [review schedule](../tools/maintenance/review-schedule.md) |

Indexes updated: root, cheat sheets, Git, Operations, Backend, Linux, Windows, Networking, Learning, Tools, Frontend, Software Design and its References. The Backend, Linux, Windows and Networking indexes gained a task table above their existing lists, and no existing link was removed. No existing guide, dated record, receipt, helper, `Private Credentials` file or the root VS Code picker was modified.

Checks completed:

- Confirmed that 88 existing link targets and the 47 new files used by this round's pages exist. Heading anchors were not machine-checked, so run the link checker once on the library.
- Ran `check_links.py` and `check_snippets.py` against a synthetic folder with seeded errors. The link checker reported every seeded broken file, anchor, reference, absolute path and whitespace problem and accepted every valid link form. The snippet checker reported all five seeded syntax errors and honored the skip marker. **Neither script has been run on this library.**
- Ran the packaging and Node examples in a scratch directory with `uv` 0.11.32, `build`, npm 10.9.9 and Vitest 5.1.2: project creation, `uv add`, `uv sync`, `uv run`, `uv tree`, `uv export`, `uv pip compile`, building a wheel and source archive, and a passing Vitest test. `pnpm` was only version-checked.
- Checked the templates. `systemd-analyze verify` accepted the unit files and timer apart from reporting the placeholder executables as missing; `systemd-analyze calendar` accepted the timer expression; `docker compose config -q` passed on the Compose file with empty stand-in `.env` and secret files; both YAML files parsed with PyYAML; `bash -n` and ShellCheck 0.11.0 passed on the backup script; actionlint passed on the workflow in a temporary Git repository.
- Not checked: `nginx -t` and `logrotate --debug` (neither tool was available), what the backup script does against a real PostgreSQL database, whether any unit starts, Docker image builds, `npm create` scaffolding, ESLint and Prettier commands, `uv python install`, publishing, and every Windows, Android and network command in the earlier guides. Version tags and image tags remain examples to confirm against current releases.

## First checker run on the library, 8 December 2026

Both scripts were run from the library root, excluding `ai/memory-notes/source-records`, `Private Credentials` and `_resources`.

- `check_links.py`: 394 Markdown files and 2996 local links, 0 problems. This supersedes the notes above that heading anchors were not machine-checked. The first run reported 1 problem, a false positive on a PowerShell line starting `[Convert]::`, fixed in the checker.
- `check_snippets.py`: 1183 fenced blocks checked (881 bash, 34 ini, 26 json, 2 jsonc, 205 python, 4 toml, 31 yaml), 0 failed. The first run flagged 71. Most were checker faults (fences indented inside list items, headerless ini fragments, `<placeholder>` text), fixed in the checker. Sixteen were real findings: four fenced blocks were relabelled, a missing comma, a missing `pass`, one unquoted `let` expression and two unterminated `if` examples were corrected, and eight blocks that are not plain shell or Python (Colab notebook cells, an env example with a quoted placeholder, an abbreviated JSON sketch, a shell-and-REPL mix) got a `snippet-check: skip` marker.
- These are syntax checks only. They do not show that any command works. Edited older files: the AI certainty guide, the Django complex-logic guide, the Flask offline quiz guide, the cPanel and nginx deployment notes, the Bash scripting guide, the clinical JSON schemas and the MariaDB migration notes.

## Retirement of archived copies on 23 December 2026

The entries above describe earlier passes. These archived copies were later removed, after their reusable content was moved into current guides. The removed files remain in Git history at commit `9b47550`, under their previous paths.

| Removed | Where the useful content went |
| --- | --- |
| Memory-export source records | [Working preferences](../agent-workflows/working-preferences.md), [repository and CI checklist](../git/github-actions/repository-and-ci-checklist.md), [project notes](../projects/README.md), and the matching Android, design, frontend and clinical guides |
| Saved nginx documentation copies | [Nginx essentials](../operations/nginx/nginx-essentials.md) |
| Saved MultiCodex guides | [Manual setup and review record](../ide/multicodex/manual-setup.md) |
| AI context report notes | [Source review packets](../agent-workflows/source-review-packets.md#sizing-a-context-bundle-for-an-ai-model) |
| Termux installation transcript | [Termux compact guide](../systems/termux/termux-comprehensive-compact-guide.md) |

## Project documents added on 23 December 2026

Twenty uploaded files from Munassiq, Clinic (backend and frontend) and ShiftReport were distributed into topic guides and short project pages. Exact commands, environment settings and run evidence stay in those repositories. Nothing was built, run or re-tested.

| Material | Where it went |
| --- | --- |
| Agent rules | [Instructions and handoffs](../agent-workflows/instructions-and-handoffs.md#authorization-and-execution-rules-worth-stating) |
| Workflow and Git notes | [Actions guide](../git/github-actions/github-actions-builds-artifacts-and-releases.md#practices-from-multi-platform-and-android-projects), [security policy](../git/github-repository-and-ci.md#security-policy-file) |
| Accounts and dashboard | [Sessions and permissions](../backend/security/sessions-permissions-and-private-storage.md#patterns-for-accounts-uploads-and-browser-sessions) |
| Deployment, setup and bundles | [Home server](../operations/deployment/home-server-with-static-ip-https.md), [release verification](../operations/deployment/verify-release-bundles.md), [packaging](../operations/deployment/windows-packaging.md) |
| Android and design | [Server connection](../android/devices-and-ui/connecting-to-a-self-hosted-server.md), [UI checks](../android/devices-and-ui/native-ui-and-device-checks.md) |
| Telegram and locations | [Telegram as a store](../networking/telegram/telegram-as-a-shared-store.md), [location data](../backend/databases/seeding-location-data.md) |
| Project decisions | [Munassiq](../projects/munassiq/README.md), [Clinic](../software-design/project-invariants.md), [ShiftReport](../software-design/project-invariants.md) |

A second batch of twenty ShiftReport files was added the same day. Workstation paths, account names and certificate fingerprints were left out.

| Material | Where it went |
| --- | --- |
| Android tests and device checks | [Instrumentation and emulator testing](../android/devices-and-ui/instrumentation-and-emulator-testing.md) |
| Build and troubleshooting | [Toolchain upgrade lessons](../android/build-and-toolchains/build-cache-troubleshooting.md#lessons-from-a-coordinated-toolchain-upgrade) |
| Windows packaging and requirements | [Tk applications](../operations/deployment/windows-packaging.md#native-tk-and-customtkinter-applications) |
| Git and workflow operations | [Evidence and cleanup](../git/github-actions/github-actions-builds-artifacts-and-releases.md#keep-evidence-then-clean-up) |
| Demo, interop and web map | [Demo and parity](../verification-and-recovery/isolated-demos-and-client-parity.md#building-a-demo-and-a-parity-map) |
| Architecture, protocol, setup, design, About | [ShiftReport architecture](../networking/telegram/telegram-as-a-shared-store.md) |
| `extract_vba.py` | [VBA extraction](../tools/vba/README.md) |

Telegram identifier collection and the shared Android workstation layout were already covered and were not copied again.

A third batch of 19 Aqaqeer verification files was added the same day. The reusable methods went into the verification, backup, signing, instrumentation and secrets guides, a generic [JUnit reconciler](../tools/testing/README.md) and [Aqaqeer's tooling page](../android/devices-and-ui/instrumentation-and-emulator-testing.md). Device serials and workstation paths were left out; project scripts were not copied.

A fourth batch of 20 Aqaqeer documents and scripts was added the same day: reusable points went into the handoff, CSV import, backup, demo, Telegram, release, Actions and testing-tool pages, with a project summary in [Aqaqeer implementation notes](../software-design/scoping-small-team-apps.md). The detailed requirements, architecture, Arabic user guide, run history and sample drug table stay in the project repository.

Also on 23 December 2026: project-neutral rewrites of the supplied scripts were added as [reference scripts](../tools/reference-scripts.md) (tested with fakes only), and a supplied Arabic [prompting guide](../ai/prompting/medical-study-prompting-guide.md) and prompt library were copied with only titles and links changed; their external claims were not rechecked.

Later that day: [corrected copies](../projects/aqaqeer/fixed-scripts/README.md) of five supplied scripts; the [video style library](../design-and-documents/medical-animation-style-library.md) (video links removed, content not rechecked); generalized versions of a [checklist workflow](../design-and-documents/checklist-booklet-from-pasted-text.md) and a [chapter rewrite brief](../agent-workflows/prompts/writing-and-communication/restructure-a-reference-chapter.md).

A second pass on 23 December 2026 finished reading the long project documents and added the missing points to the CI, emulator, signing, offline-recovery and data-import guides. It also checked the two medical prompting files and the video style library against their linked sources:

- Replaced a broken WHO link and an unreachable NICE link in the [prompting guide](../ai/prompting/medical-study-prompting-guide.md).
- Qualified the Larsen trial summary in the prompt library (testing with feedback; 40 participants completed).
- Added a [pharmacology check](../design-and-documents/medical-animation-style-library.md#pharmacology-check) to the video style library.
- The `hw.heapSize` setting was confirmed in the emulator action's source; whether the emulator ignores it was not tested.
- Sources were read as fetched pages, in places only the relevant part or abstract. Link anchors and the videos themselves were not checked.

Later on 23 December 2026, at the owner's request, project-bound rules and notes were rewritten as project-neutral guides that name the project only as an example. The project pages they replaced were removed, including status snapshots, which were not carried over. Git history keeps the originals. Links into a local `IT Projects` folder, which this repository does not contain, became plain names. Product plans, feature ideas, data definitions, extraction prompts and the corrected Aqaqeer scripts stay under [projects](../projects/README.md).

Also on 23 December 2026, at the owner's request, the structure was tidied: the workstation Django deployment guide became a folder of smaller files, two glued Flask-on-Windows guides became one, the Termux encyclopedia gained headings, folder indexes stopped repeating their links, a few single-guide folders and stub pages were merged, and the old-to-new path map was removed. The VS Code GitHub Actions guide moved from the root to [ide](../ide/vscode-github-actions-hints-and-pickers.md) with its text unchanged; its workstation installers expect the old path.

## 2026-12-25 — Two Android review documents integrated

At the owner's request, two source-reading reviews were distilled into project-agnostic guides. Neither source was re-tested and neither was built, so all device-specific claims are hypotheses, not results.

| Source review (source documents supplied inline, 2026-12) | Current home |
| --- | --- |
| Android Compose UI design critique (Mukhtabir-style, 3 rounds + extension: hierarchy, consolidation, consistency, accessibility, charts, themes, phased plan, verification, open decisions, evidence index) | [Android UI consolidation, hierarchy and visual elegance](../android/devices-and-ui/android-ui-consolidation-review.md) |
| Android Telegram-edition review (Munassiq-style: critical C1–C6, quick wins Q1–Q14, smaller S1–S13, longer-term L1–L5, extended designs E1–E12, roadmap, verification drill) | [Native app resilience, recovery and edge-case review](../android/devices-and-ui/native-app-resilience-review.md) |

The exact project file paths, package names, literal string keys and file names were kept out; the guides carry the generalizable lessons, the proposed component/token sets, phased plans, verification drills and open questions instead. No builds, tests or emulator runs were performed, and nothing was changed in the adopting projects.

## 2026-12-25 — Open branch arena/2dd37fff-notes merged into the session branch

At the owner's request, the open branch `arena/2dd37fff-notes` (PR #7, one commit adding three guides) was compared against the session branch and merged in. The branch also contained the three guides the owner had supplied as source conversations. All three guides were read in full on merge; one artifact (`Prevention checklist: [ ]` in the OWASP guide) was found and fixed.

| Source material | Current home |
| --- | --- |
| Lightweight Linux local AI runners (engines: Ollama/llama.cpp/KoboldCpp; CPU builds; minimal UIs; low-RAM tuning; recipes) | [Lightweight Local AI Runners on Linux](../ai/local-models/lightweight-local-ai-runners-on-linux.md) |
| Kotlin Android development learning roadmap (stages 0–7, milestone plan, release pointers) | [Kotlin Android Development: Learning Roadmap and Project Plan](../android/kotlin-android-learning-roadmap.md) |
| OWASP Top 10:2025 comprehensive guide (program guidance, all ten categories, 30-60-90 plan, control mapping) | [OWASP Top 10:2025](../backend/security/owasp-top-10-2025-guide.md) |

Verification: all three new files' relative links were checked on merge; the library-wide link check runs clean. The guides are project-neutral (exact model files, ports, package names and commands remain with the adopting project). No builds, tests or downloads were run. Note the clone is shallow (only the `92d8f87` merge commit is available), so per-file history beyond that merge and the `dcb1c84` PR commit was not available.

## 2026-12-25 — Extensions to the three new guides

At the owner's request, three small, expertise-grounded sections were added to the merged guides (no new files). All claims are qualitative guidance, not re-tested.

| Guide | Extension |
| --- | --- |
| [Lightweight Local AI Runners on Linux](../ai/local-models/lightweight-local-ai-runners-on-linux.md) | New section 10: troubleshooting table (SIGILL/illegal instruction, SIGILL/load failures, swap thrash, OOM, UI/engine failures, keep-alive) + cross-link to the OWASP guide for LAN exposure |
| [Kotlin Android Learning Roadmap](../android/kotlin-android-learning-roadmap.md) | New section 11: common pitfalls in the first milestones (premature DI, state in `remember`, I/O on the main thread, missing states, 40-parameter composables, hardcoded strings, missing previews, business state in the bundle, no migrations, DataStore, library sprawl, happy-path-only tests, skipped static checks, unverified adaptive layouts/RTL) + cross-links to the UI/resilience reviews |
| [OWASP Top 10:2025](../backend/security/owasp-top-10-2025-guide.md) | New section 9: a concrete CI-gate sketch (two-account authz smoke test, config baseline diff, SBOM/dependency audit, fault-injection, detection smoke test) with three rules (gate on what matters, fail closed, keep evidence); section 8 now cross-links the resilience review |

## 2026-12-25 — Outdated-information verification (web-checked against Nov–Dec 2026 sources)

| Guide | Stale item found | Status / fix applied |
| --- | --- | --- |
| AI runners | Llama Chat naming; llama-server default port is now **9931** (older 8080); `--no-ui` flag name; built-in UI has no login → localhost only | Updated (§1, §6 recipe) |
| AI runners | Ollama **`/v1` endpoint ignores `num_ctx`** (issue #16814 open, fix PR #16825 unmerged as of late 2026); default window is VRAM-derived (4K <24 GiB / 32K 24–48 GiB / 256K ≥48 GiB) | Added troubleshooting row + `OLLAMA_CONTEXT_LENGTH`/Modelfile guidance (§10) |
| AI runners | KoboldCpp AVX/AVX2 tier wording; `--noavx2`/`--failsafe` (oldpc: AVX1 + CUDA 11, renamed v1.94) | Updated compatibility table + worked-example note (§3) |
| AI runners | 2026 additions not in the table: Alpaca (Flathub/GTK), ollux (GitHub), Mallama (Python/Flask); Ollama-TUI/lmux/Valinor marked unverified in the source notes | Added Alpaca/ollux rows + unverified note (§5, §9) |
| Kotlin roadmap | AGP 9.x confirmed current (JDK 17, Gradle 9.x, API 37; AGP 10 will mandate the Variant API) | Added version note (§2); JDK 17+ claim unchanged |
| OWASP Top 10:2025 | A03 highest average incidence claim verified (5.19%; ~11 CVEs; 248 CWEs total across categories) | Wording sharpened in §2/§4 (as documented share + avg-incidence); no stale numbers found |
| Kotlin roadmap | `developer.android.google.cn/codelabs/basic-android-kotlin-compose-first-app` — Chinese mirror, unreachable from the session; official URL [developer.android.com/codelabs/basic-android-kotlin-compose-first-app](https://developer.android.com/codelabs/basic-android-kotlin-compose-first-app) verified current (page live, Nov 2026) | **Fixed** — .cn link replaced with the official URL in the Kotlin roadmap |

## 2026-12-25 — Current standards landscape (verified against official OWASP/Android sources, not pinned to one edition year)

Checked across the guides in this library so nothing carries a stale edition or missed standard. Where a newer edition exists, the guide names the newer one; where the older one is still current, it stays.

| Area | Current edition / standard | What changed since last rewrite | Guide action |
| --- | --- | --- | --- |
| OWASP Top 10 (web) | **2025 final** (2021 superseded); 589 CWEs examined → 248 mapped; A03/A10 new; SSRF folded into A01; A02 at #2 | Repo confirms `2025/` folder, no 2026 edition; blog claims of a "2026 RC1" (Nov 2026) are **not** corroborated by the official project page or repository | OWASP guide unchanged (it is correctly grounded in the 2025 edition) |
| OWASP ASVS | **5.0.0** (30 May 2025): 345 requirements, 17 chapters, L1 70 / L2 183 / L3 92; 5.0.1 patch is the next target | Unchanged since prior check | OWASP guide already cites ASVS; 5.0.0 remains the citation |
| OWASP API Security Top 10 | **2023** — latest edition; OWASP has published only 2019 and 2023 | Unchanged | No API-specific guide in this library; noted as the API companion standard |
| OWASP LLM Top 10 | **2026 (v1.0), published August 2026** — LLM01 Prompt Injection … LLM10 Improper Output Handling (7,714 incidents → 6,639 classified) | **Newer edition than the guide set knew** | Guided out-of-scope: no LLM/GenAI guide exists in this library; flagged for a follow-up |
| OWASP Agentic Applications Top 10 | **2026 (version 2026, December 2025)** — ASI01 Agent Goal Hijack … ASI10 Rogue Agents | Newer edition | Same flag; no agents guide in this library |
| OWASP Cheat Sheet Series | ~121 published sheets; actively updated (MCP/RAG/AI-Agent sheets added 2026); index maps to ASVS 5.0.x and Top 10 (2021 mapping) | Unchanged | Guardrail already in the OWASP guide; 2021 cross-map noted as a known gap |
| Android / Kotlin / Compose | AGP **9.5.x stable** (9.6 line in RC; 9.7-alpha); JDK 17 floor holds; Compose **1.13 / BOM 2026.11.01** stable (needs Kotlin 2.2+, compileSdk 37.1); Material 3 **1.5** stable; M2 / value-based text fields / ConstraintLayout deprecated; Android 17 stable in testing, Studio 2026.2.3 stable | Kotlin roadmap said "AGP 9.x" — 9.6-rc/9.7-alpha now visible | Kotlin roadmap §2 note already covers 9.x as late-2026; Compose 1.13 deprecations noted as a follow-up |
| Linux local AI tools | llama.cpp: **Llama Chat** UI (default port 9931, no login); Ollama: `/v1` ignores `num_ctx`; KoboldCpp: `--noavx2`/`--failsafe` verified | Already applied in d35be73 | No further change |

No guide file is re-anchored to a specific edition year; editions in titles remain historical identifiers.

## 2026-12-25 — Extension pass: OWASP sibling standards + Android 1.x deprecation notes

Guides extended beyond the original 10 sections/flows, per an explicit "extend a lot" ask:

| Guide | Extension | Detail |
| --- | --- | --- |
| OWASP Top 10 guide | 10 → 12 sections | §8 relationship table rewritten with current versions (ASVS 5.0.0, API Top 10 2023, LLM Top 10 2026, Agentic 2026, Cheat Sheet Series + 2021-map gap, 2026 web RC1 blog-claim refutation); **new §9** ASVS 5.0.0 acceptance-criteria baseline (345 reqs, 17 chapters, L1/L2/L3 = 70/183/92, Top-10→ASVS chapter map); **new §10** LLM and agentic applications (LLM Top 10 2026 v1.0 table + Agentic 2026 ASI01–ASI10 + "read them together" guidance); CI gate renumbered to §11; References to §12 with ASVS/LLM/Agentic/API/Cheat-Sheet-Series citations |
| Kotlin Android roadmap | Stage 2 gains "Compose is one moving target" paragraph | Kotlin 2.2+/compileSdk 37.1 floor, flexbox/grid stable, deprecation of value-based fields, Material 2 and ConstraintLayout/MotionLayout for Compose; "release notes, not codelabs" guidance |

## 2026-12-25 — Sibling OWASP guides extracted into separate files

Three new guides in `backend/security/`, linked from the web OWASP guide and root/folder READMEs (backend count 32 → 35). Each is a reference companion with frontmatter, TOC, per-risk tables, practical test guidance and in-library companion links.

| New guide | Content | Verified against |
| --- | --- | --- |
| `api-security-top-10-2023-guide.md` | API Security Top 10 2023 (current edition; 2019→2023 mapping table; API1–API10 with what-goes-wrong/test/mitigation/web+ASVS cross-refs; 2019→2023 deltas; 8-step testing approach; web+ASVS mapping) | OWASP API Security Project page and 2023 edition TOC (api-security.owasp.org); unchanged — 2023 remains the latest |
| `llm-top-10-2026-guide.md` | LLM Top 10 2026 v1.0 (August 2026; 7,714 incidents → 6,639 classified; 3/4 community + 1/4 incidents weighting; LLM01–LLM10 with meaning/test/mitigation/web cross-refs; ranking rationale; practical mapping to web controls) | OWASP GenAI Security Project official repo (`GenAI-LLM-Top10`, `2026/README.md`) and v1.0 release record |
| `agentic-applications-top-10-2026-guide.md` | Agentic Applications Top 10 2026 (v2026, December 2025; ASI01–ASI10 with what-goes-wrong/first control/practical test; read-together framing with the LLM list; 8-step controls/verification loop; MCP Top 10 noted as beta; AIVSS noted) | OWASP GenAI Security Project release record (December 2025) and official resource page; expert review board context (NIST, European Commission, Alan Turing Institute) |

## 2026-12-25 — Cheat sheet extension: quick-reference at top of every folder README

No new files: cheat sheets now live at the very top of the folder README that covers each topic (per user instruction). Index rows added to library/cheat-sheets.md.

| Folder | Sheet location |
| --- | --- |
| ai | ai/README.md §Cheat sheet — engines/UI/low-RAM//v1 caveat |
| clinical-study | clinical-study/README.md §Cheat sheet — platform flow to case formulation |
| design-and-documents | design-and-documents/README.md §Cheat sheet — design/PDF/office/toolkit |
| hardware | hardware/README.md §Cheat sheet — CPU/SATA/echo |
| projects | projects/README.md §Cheat sheet — project notes + reusable-rule rule |
| verification-and-recovery | verification-and-recovery/README.md §Cheat sheet — evidence/recovery |
| vibe-coding | vibe-coding/README.md §Cheat sheet — basics → review → self-assessment |
| agent-workflows | agent-workflows/README.md §Cheat sheet — instructions/handoffs/prompts |
| tools | tools/README.md §Cheat sheet — scripts/templates/converters |

The Cheat Sheet Series index now covers every folder in the library (20 folders). Folders that already carried sheet rows unchanged: git, ide, systems, networking, backend, operations, android, software-design, frontend, learning, library.

## 2026-12-25 — ASVS 5.0.0 extracted into a standalone guide + .cn codelab link fix

| Change | Detail |
| --- | --- |
| New file `backend/security/asvs-5.0.0-guide.md` (backend 35 → 36) | ASVS 5.0.0 full reference: version history (5.0.1 next target), L1 70 / L2 183 / L3 92 levels, 17 chapters, Top-10→ASVS mapping, acceptance criteria + verification method, CI usage. The web guide §9 is now the quick version with a pointer. |
| Kotlin roadmap | `developer.android.google.cn/codelabs/…` (unreachable) replaced with `developer.android.com/codelabs/basic-android-kotlin-compose-first-app` (official URL verified, page live) |
| OWASP web guide | §8 ASVS row + §9 pointer sentence now link the ASVS standalone guide |
| READMEs | Root README OWASP row + library map count 35 → 36; backend README + security README rows added |

## 2026-12-28 — Reusable agent and skill kit integration

Integrated the supplied reusable agent and skill material into the [agent workflow index](../agent-workflows/README.md) and [document research toolkit](../agent-workflows/document-research-toolkit.md). Generalized business, client, authority, and local-installation wording; split the larger workflows into focused references; added the archiving, cleanup, restructuring, sourcing, balancing, lossless-editing, and safe-delivery skills plus focused roles. Linked the standard-library helpers from [reference scripts](../tools/reference-scripts.md).

Updated the root and agent-workflow indexes and the library file count. Repository link and snippet checks passed. The helper commands were exercised on synthetic fixtures; no live document task or external service was used.

Source: supplied reusable kit; guidance was generalized without a live document task.

## 2026-12-28 — MIYAAR visual identity preset integration

Integrated the supplied Syrian MIYAAR visual identity as the source-specific [MIYAAR skill](../design-and-documents/design-toolkit/skills/miyaar-visual-identity/SKILL.md), with separate token, component, bilingual, source, and verification references. Preserved the raw token, style, component, and button-geometry extracts; regenerated CSS and resolved JSON with an improved offline builder; retained the optional manifest with a marked placeholder icon rather than an invented official logo. Updated the design toolkit, design-and-documents, visual-review, tools, and root indexes.

The builder validated 750 variables across six theme/device combinations and passed synthetic checks for repeatability, missing aliases, cyclic aliases, invalid colors, expected counts, and input-overwrite protection. The raw extract was not modified. Repository link and snippet checks passed; no live Figma inspection, interface rendering, font, device, or assistive-technology test was performed.

Source: MIYAAR by obeida amin, extracted 2026-10-18. The supplied source record's attribution and license discrepancy are preserved in the package; “free” is not treated as a verified legal clearance.

## 2026-12-28 — Medical video style attachment review

Compared the supplied `MED-VIDEO-STYLES.md` with the existing [medical video style library](../design-and-documents/medical-animation-style-library.md). The attachment duplicated the reusable content but reintroduced local video links and omitted the existing metadata and pharmacology check. Kept the library's safer version and added an optional modern-design section with synthetic palette values, restrained motion recipes, and accessibility guidance. Updated the design and visual-review indexes and this source record.

No video files were added and no medical claim or pharmacology source was rechecked. The new visual suggestions are synthetic design starting points, not source-verified medical claims.

## 2026-12-28 — Archived-record consolidation and HTML theme review

At the user's direction, consolidated the Android CI evidence receipt and reviewed snapshot publication archive into existing current guides rather than retaining duplicate copies. Added missing runner/tool-version and human acceptance/approver fields to the [Android operations guide](../git/github-actions/android-kit/guides/06-operations-and-maintenance.md#store-configuration-decisions-with-the-project), redirected receipt links, and removed the archived receipt after verifying its committed version and absence of references. Consolidated general snapshot and recovery rules into [durable writes](../verification-and-recovery/durable-writes-and-offline-recovery.md#reviewed-snapshot-publication), exact-byte report delivery into [delivery guarantees](../operations/data-and-reliability/notifications-and-scheduled-jobs.md#reviewed-report-publication-and-delivery), and Telegram-specific authority, encryption and reconnect safeguards into the [encrypted backend guide](../networking/telegram/telegram-encrypted-backend.md). Updated indexes and counts and removed the archived snapshot record after the same checks.

Reviewed 17 newly attached HTML prototypes. Added only the focused, platform-specific [Material You theme tokens](../frontend/ui-templates/material-you-theme-tokens.md) reference; Material Light and Material Dark were treated as one variant. Did not import repeated phone shells or navigation, existing card, weather, terminal, food, playlist, stats or glass patterns, domain-specific screens, raw patient/card records, external scripts or external dependencies. The archived snapshot review's 3,500-character pointer budget was a project policy, not a universal transport limit, and was not promoted into general guidance.

Source: distilled from source-only reviews of the archived records and 17 supplied HTML prototypes; no live browser, device, rendering, accessibility or report-delivery test was performed. Repository link and snippet checks passed.

## 2027-01-01 — Eleven attached guides integrated, extended and split

Eleven draft files were supplied. Each was read in full, split where it covered more than one subject, corrected against current vendor and project documentation, and placed in the topic folder that owns the subject.

| Supplied draft | Destination | Main correction |
| --- | --- | --- |
| Local DNS and intranet hosting for 100+ users | [Local DNS and intranet hosting](../networking/local-dns-and-intranet-hosting/README.md), four guides plus index | `.local` demoted below `.internal` and `home.arpa`; the `.internal` reservation (ICANN, 29 July 2024) and RFC 8375 added; the `resolv.conf` breakage after `DNSStubListener=no` explained |
| Ubuntu RTL8168 and `ethtool` | [Realtek RTL8168, ethtool and persistence](../networking/ethernet-link-troubleshooting/realtek-rtl8168-ethtool-and-persistence.md) | Package locations verified (Debian 13 `non-free`, Ubuntu 26.04 `universe`); the DKMS rebuild risk and Debian's build-tested ceiling stated; the `sleep 5` unit replaced by a device-dependent one |
| Debian 13.8 against Xubuntu 26.04 on a Pentium 4 | [64-bit legacy distribution choice](../systems/linux/legacy-64bit-distribution-choice.md) | Ubuntu 26.04 facts confirmed (23 April 2026, Linux 7.0, GNOME 50 Wayland-only, 6 GB desktop minimum, Xubuntu as a flavour); Debian 13 `i386` is a co-architecture only, which the older i386 guide now states |
| Xubuntu 26.04 Snap removal | [Remove Snap and install native packages](../systems/linux/remove-snap-and-install-native-packages.md) | Snap list corrected for 26.04 (adds `desktop-security-center`, `prompting-client`); Mozilla key fingerprint confirmed and the deb822 source form added; memory and disk figures labelled as the draft's estimates |
| Linux process kill | [Processes, signals and safe termination](../systems/linux/process-management-and-signals.md) | Kept the signal table and the `D`/`Z` explanation; added the "pick one mechanism" rule and the systemd stop path |
| `unattended-upgrades` | [unattended-upgrades operations](../systems/linux/unattended-upgrades-operations.md) | Timer default schedules and the `apt.systemd.daily` chain documented; the packaged `50unattended-upgrades` is no longer edited, a `52-…-local` override is prescribed; `Allowed-Origins` against `Origins-Pattern`, and the `Automatic-Reboot-WithUsers` default, added |
| `error: invalid environment block` | [GRUB environment block recovery](../systems/linux/grub-invalid-environment-block-recovery.md) | Kept the four scenarios; block format confirmed (1024 bytes, `#` padding, `grub-editenv` only); an explicit warning against `grub-install` added |
| Arabic calligraphy and digital fonts | [Arabic typography and calligraphy](../design-and-documents/arabic-typography/README.md), three guides plus index | Thuluth and Diwani are not available under an open licence and no such face exists on Google Fonts; Tasmeem was discontinued in April 2021; square Kufic is a grid construction, not a typeface; mirror sites flagged as unreliable |
| `SECURITY_AUDIT.md` (current and superseded copy) | [Security audit review](../agent-workflows/prompts/security-and-compliance/security-audit-review.md) | Generalised to placeholders, then extended to cover tenancy, dependency currency, infrastructure, privacy and platform integration |
| `PRODUCTION_READINESS.md` | [Production readiness review](../agent-workflows/prompts/security-and-compliance/production-readiness-review.md) | 17 items extended to 45 across install, data safety, operations, support, licensing and release |
| `LEGAL_AND_SELLING.md` | [Legal and selling preparation](../agent-workflows/prompts/security-and-compliance/legal-and-selling-preparation.md) | Regulated claims widened beyond medical devices; AI features, minors, retention reality, data-subject paths, store declarations and record-keeping added |

The superseded `SECURITY_AUDIT_old.md` was confirmed to be a strict subset of the current file — identical except for the missing A15 (tenant isolation) and A16 (dependency versions) items — so nothing unique was lost when it was dropped instead of added.

The shared rules were distilled into the guides that own the topic rather than duplicated: private-name rules into [DNS basics](../networking/dns-basics-and-troubleshooting.md#local-overrides), the server side of a local site into [Virtual hosts](../networking/virtual-hosts.md#server-side-what-the-host-must-do), the quick `ethtool` path already in [Linux link commands](../networking/ethernet-link-troubleshooting/linux-link-commands.md#go-deeper), and low-memory settings shared by both distribution guides in [Low-RAM desktop tuning](../systems/linux/low-ram-desktop-tuning.md).

New cross-references were added to the [networking](../networking/README.md), [Linux](../systems/linux/README.md), [systems](../systems/README.md), [design](../design-and-documents/README.md) and [prompt](../agent-workflows/prompts/README.md) indexes, the [main index](../README.md), the [symptom index](symptom-index.md), the [glossary](glossary.md) and the [learning paths](learning-paths.md).

### Field confirmation, 1 January 2027

The owner of the [Pentium 4 case record](../networking/ethernet-link-troubleshooting/case-record-pentium-4-desktop.md) reported that `sudo ethtool -s <interface> speed 100 duplex full autoneg on` still brings the link up when run by hand on the RTL8168 rev 03 machine, which is the one piece of the Ethernet work that has now been tried on hardware. The wording was recorded as "worked by hand, boot-time behaviour unconfirmed" rather than as a fix: the open item stays the `eth100.service` result after a reboot, and the record now lists the exact commands and expected output for that check. The guides were adjusted in one respect only — a command that exits 0 can leave the old advertisement in place, so the read-back is presented as part of the procedure, not as an optional extra. No gigabit link has been tested on that machine.

Source: distilled from source-only reviews of the eleven supplied drafts plus vendor and project documentation read in January 2027 (dnsmasq manual, systemd-resolved documentation, RFC 8375, ICANN `.internal` resolution, Technitium documentation, Debian 13 release information, Canonical's Ubuntu 26.04 release material, Debian and Ubuntu package indexes for `r8168-dkms`, snap sets reported for 26.04, Mozilla's Linux repository instructions, GRUB environment block format, Google Fonts and the font projects' repositories, WinSoft's Tasmeem discontinuation notice, kernel memory-tuning guidance, and current `unattended-upgrades` practice). No DNS server, web server, interface negotiation (beyond the owner's report above), upgrade, boot repair, font or review prompt was executed or measured by this pass: the guides say so where the outcome would otherwise be implied. Repository link and snippet checks passed after the integration.

## 2027-01-01 — Beginner course, Syrian legal note, and the restored Arabic links

Twelve numbered guides arrived as one beginner course and were kept together as a course rather than scattered into topic folders: [programming foundations](../learning/programming-foundations/README.md). Splitting them would have destroyed the thing that makes them useful — the order, the shared example project and the cross-references ("guide 3 explains crash logs"), which are now clickable.

| Guide | What was checked before keeping it |
| --- | --- |
| 1. Git | Commands match the current manual for `switch`, `restore`, `reset`, `revert` and `push --force-with-lease`; the undo table and the "dangerous commands" block are correct as written |
| 2. HTTP and JSON | Status semantics against RFC 9110; the Flask, DRF and Vite examples are syntax-checked, not run |
| 3. Errors and logs | Traceback shape and the framework-specific errors are current; the sample logs stay illustrative |
| 4. Databases and SQL | SQLite dialect and PostgreSQL 18 documented behaviour; no statement was executed |
| 5. Login and permissions | Password storage and session advice against Django's authentication docs and the OWASP cheat sheets; the DRF token section matches current DRF |
| 6. Linux basics | `systemd` and OpenSSH syntax current; unit files are examples |
| 7. Testing | pytest, Vitest, Playwright and Android test commands current |
| 8. Deployment and networking | RFC 6598 for `100.64.0.0/10`, plus Nginx and Tailscale behaviour |
| 9. Project structure | Framework conventions, no generator run |
| 10. Reviewing AI code | The method is the draft's own, extended with the library's review checklists |
| 11. Security and recovery | Consistent with OWASP Top 10 2025 and the library's secret-cleanup guide |
| 12. Android basics | Verified against the Android developer documentation: `ACCESS_LOCAL_NETWORK` for API 37 and its Play declaration, API 36 required since 31 August 2026 with API 37 announced for August 2027, the 16 KB page-size deadline of 1 February 2027, Billing Library 9 in August 2027, and the developer-verification rollout that began in January 2027 with `adb` exempt and an "advanced flow" for unverified developers |

Guide 12's release section was the only place where the draft was behind: it named the API 36 requirement correctly but had no date for the next step and no detail on developer verification. Both were added, with the one-time waiting period, the free limited-distribution account, the US$25 full account and the 1 March 2027 guidance to app stores.

The [Syrian legal note](../agent-workflows/prompts/security-and-compliance/syria-app-licensing-data-and-selling.md) was kept in full and moved beside the checklist it belongs to, kept clearly marked as a country example rather than advice. Three things changed. The Play account and verification gap it flagged as unresearched is now answered and linked to guide 12. The Telegram API terms were re-read and the six duties match. The library's own related material — Git history as proof of authorship, AI-generated code provenance, and the security and production reviews — is now cross-referenced. Every statutory citation still rests on the secondary sources listed beside it; the primary texts were not obtained.

The Arabic typography catalogue had nine links from the original draft missing. All nine were restored and, where possible, improved: the SIL project pages for Scheherazade New (release 4.500, 15 April 2026) and Alkalami (3.000), the OFL's current home at openfontlicense.org with the note that `scripts.sil.org/OFL` now redirects there, the Unicode charts and UAX #9, the `Aref Ruqaa Ink` and Reem Kufi Fun/Ink specimens, and the two galleries the draft pointed at. That last addition corrected a claim of my own: CalligArab serves in-house *Layla Thuluth* and *Layla Diwani* cuts, so "there is no Thuluth or Diwani font" was too strong. The accurate statement, now in both the catalogue and the anatomy guide, is that neither style has a family on Google Fonts or in SIL's catalogue, so nothing under the OFL can be shipped without a separate licence check.

Source: distilled from twelve supplied course drafts, a supplied country research note and the supplied calligraphy draft, plus pages read on 1 January 2027 (Android developer documentation, Play Console policy pages, Telegram API terms, openfontlicense.org, software.sil.org, CalligArab and Arabic Calligraphy Fonts). No course project was built or deployed, no Syrian statute was obtained, and no font was downloaded or rendered. Repository link and snippet checks pass over every file touched.

## 2027-01-02 — Primary regulatory sources, full-repository audit, and two splits

Three scanned Ministry of Health PDFs arrived at the end of the session: Decision 24/T (5 pages) plus Annex 1 (the application form) and Annex 2 (the required-documents list), 1 page each. Their text layer extracts as mojibake — the Arabic is set in a legacy encoding with no ToUnicode map — so each page was rendered to an image at 150 dpi and read visually, and the result was written as [Decision 24/T on electronic health app licensing](../agent-workflows/prompts/security-and-compliance/syria-decision-24-t-app-licensing-requirements.md). The transcription gives the Arabic for every defined term and every annex field, because those are the words that appear on the forms.

What the primary text changed in the country note:

- The approval itself is **valid two years**, then renewed by a fresh approval applied for at least 30 days before expiry. The earlier note treated licensing as a one-off.
- **Hosting must be inside Syria** for patient and health data. The note had listed data residency as an open question.
- Apps are **classified into three classes**, and the class decides whether the review committee or the Informatics Directorate handles the file. Annex 3, which defines the classes, was not supplied.
- **Two named officers** are required — a scientific officer for medical content, a data protection officer for confidentiality — and Article 6 gives both personal liability.
- **Artificial intelligence may not be the source of confidential information** without review by the treating medical team, **before-and-after photographs and patient testimonials are banned as advertising**, and the accredited version may not be updated without Ministry approval.
- Decision 24/T **repeals Decision 13/T of 2023**. The signed copy is dated 18 August 2025; the news report the note originally cited dated its announcement to 2 December 2025. Both dates are now recorded with that distinction.

The PDFs are not stored in the repository, which holds no binaries. The transcription says what it is: a summary with quotation from images, not a certified copy.

The [library maintenance guide](../tools/maintenance/README.md#review-a-library-reorganization) carries the reusable review procedure. The audit's structural results: 14 orphaned files fixed (thirteen Kobo skills and examples that were documented only inside a code block, and one pagination reference named in backticks), one duplicated document merged, one misfiled guide moved, and two oversized files split.

The splits kept every anchor: the Termux encyclopedia became [an index](../systems/termux/termux-encyclopedia.md) and four volumes, and the Django guide became [an index](../backend/django/django-web-server-and-complex-logic.md) with parts 1 and 2, keeping the original section numbers. The GitHub workflow review had two homes — a 30-line standalone file and a 54-line skill — and the standalone file's method was merged into the skill's checklist before the file was removed. `android-hosts-file.md` moved from `routing-and-addressing/` to `local-dns-and-intranet-hosting/`, where the other local-name material lives, with both referencing indexes updated.

Source: the three PDFs above, read as images; a scripted audit of all 535 Markdown files; and the two maintenance checkers. No guide's instructions were executed, no external link was tested, and no rendering was inspected. Repository link and snippet checks pass at the end of the pass.

## 2027-01-02 (later) — Second-level split: nine Termux volumes and six Django parts, each extended

The first cut of the two oversized guides was rejected as insufficient, correctly: the Termux encyclopedia had become four volumes of 343, 475, 559 and 581 lines, and the Django guide two parts of 901 and 841. Both were divided, and neither was *extended* — the text was moved, not grown. This pass splits both to one topic per file and adds a **current practice** section to every resulting file, written against the state of the projects in January 2027.

| Guide | Before | After |
| --- | --- | --- |
| [Termux encyclopedia](../systems/termux/termux-encyclopedia.md) | index + 4 volumes (343–581 lines) | index + 9 volumes (238–470 lines) |
| [Django web server](../backend/django/django-web-server-and-complex-logic.md) | index + 2 parts (841, 901) | index + 6 parts (289–632) |

Nothing was removed. Part and section numbers are unchanged, so "Part 17" and "section 14" still resolve exactly as before; the index pages gained a second level (guide index → volume index → part) and every file opens with the list of parts it contains. Roughly 1,900 lines of new material were added across the fifteen files.

**What the Termux extension records** (Play Store, F-Droid and Android background-execution behaviour, checked 2 January 2027):

- The **Google Play build is an abandoned fork**, frozen at roughly the feature level of v0.108, signed with different keys. It cannot be updated into an F-Droid install, and switching requires uninstalling the base app *and every companion app* — which deletes `~`. The official sources are F-Droid and the GitHub releases.
- **Android 12+ phantom-process killer**: background work is reaped without warning unless battery is set to Unrestricted, "Pause app activity if unused" is disabled, the app is locked in recents, and `termux-wake-lock` is held. The `settings put … phantom_procs false` escape hatch is device-wide and needs ADB.
- **Mirrors and keys**: `termux-change-repo` is the fix for 404s and signature errors; `tur-repo` remnants are the usual cause of `CANNOT LINK EXECUTABLE`.
- **Termux:API needs two halves** (app + package) and per-feature runtime permissions; sensor sampling stops when the screen is off.
- `termux-job-scheduler` (Android JobScheduler, 15-minute floor, survives app death) versus `termux-services`/runit versus `tmux` + wake lock — three mechanisms with three different guarantees.
- Emulation arithmetic: `proot-distro` runs a same-architecture rootfs near-native; QEMU on an unrooted device is pure software emulation and is not a practical desktop.

**What the Django extension records** (release pages and download page, checked 2 January 2027):

- **Supported versions**: 5.2 LTS (5.2.20, extended support to April 2028), 6.0 (out of mainstream since 4 August 2026, security only to April 2027 — do not start new work on it), 6.1 (6.1.4, mainstream to April 2027), 6.2 LTS in April 2027. From Django 2028 the versioning changes to `YYYY` with three-year support for every feature release.
- **Floors**: 6.1 requires Python 3.12–3.15, PostgreSQL 15+, MySQL 8.4+, MariaDB 10.11+, SQLite 3.37+.
- **Django 6.0**: native CSP (`ContentSecurityPolicyMiddleware`, `SECURE_CSP`/`SECURE_CSP_REPORT_ONLY`, `CSP.SELF`/`CSP.NONCE`, the `csp` context processor, `csp_override`/`csp_exempt`), template partials (`{% partialdef %}`/`{% partial %}` and `template_name#partial`, including in `render`), the **tasks framework** (`django.tasks`, `@task`, `.enqueue()`, `TASKS`) whose only bundled backends are `ImmediateBackend` (synchronous) and `DummyBackend` — **no worker ships**, so Celery/RQ/dramatiq still decide production reliability — `AsyncPaginator`/`AsyncPage`, and PBKDF2 raised to 1,200,000 iterations.
- **Django 6.1**: `QuerySet.fetch_mode()` with `FETCH_ONE`/`FETCH_PEERS`/`FETCH_RAISE` (`FieldFetchBlocked` turns N+1 into an exception); `first()`/`last()` no longer fall back to primary-key ordering after a bare `order_by()`; `forkserver` parallel test databases; `MAILERS` introduced and slated to replace `EMAIL_BACKEND` in 7.0.

Sources: `docs.djangoproject.com` release notes for 6.0 and 6.1 and the Django download page (support dates and latest patch versions); `termux` wiki pages on package management, SSH, X11 and Termux:API, the F-Droid listing, and the maintainers' statements about the Google Play fork. Package names in the Termux volumes that vary by mirror are flagged in the text (`pkg search` first).

Checks at the end of this pass: 544 Markdown files, 4,389 local links, 0 link problems, snippet check clean. No command in either guide was executed on a device, and no Django project was built or deployed as part of the pass.
