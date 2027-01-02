# Repository audit, 2 January 2027

A full pass over the whole repository: what was checked, what was found, what was changed, and what is still worth doing. Written so that the next pass starts from facts instead of re-deriving them.

[Library](README.md) · [Main index](../README.md)

- [Scope and method](#scope-and-method)
- [What the checks found](#what-the-checks-found)
- [What was changed](#what-was-changed)
- [Folder structure review](#folder-structure-review)
- [Proposals considered and rejected](#proposals-considered-and-rejected)
- [Backlog, in priority order](#backlog-in-priority-order)
- [What this audit does not cover](#what-this-audit-does-not-cover)

## Scope and method

| Item | Count |
| --- | --- |
| Markdown files | 535 (544 after the January 2027 second-level split) |
| Top-level folders | 20 plus `AGENTS.md` and `README.md` |
| Folders in total | 138 |
| Local links checked | 4,296 (4,389 after the second-level split) |
| Fenced code blocks parsed | 1,380 (bash, Python, JSON, TOML, INI, JSONC) |
| Folders | 96 |

Four mechanical audits were run over every file:

1. **Links** — `tools/maintenance/check_links.py`: every relative link resolves, and every `#anchor` matches a heading slug in the target file (GitHub slug rules, including the double-hyphen behaviour around en dashes).
2. **Snippets** — `tools/maintenance/check_snippets.py`: fenced `bash`/`sh`, `python`, `json`, `jsonc`, `toml` and `ini` blocks are parsed or syntax-checked. YAML is skipped because PyYAML is not installed in this environment; that is the only reason for the 33 unchecked blocks.
3. **Orphans** — a script that resolves every link (including percent-encoded Arabic filenames) and reports any file with no inbound link. This is what catches a new guide that was written but never indexed.
4. **Structure** — folder and file names, folders without a `README.md`, duplicate H1 titles, files above 600 lines, and a keyword scan for files filed under the wrong topic (`android` outside `android/`, `django` outside `backend/django/`, and so on).

Claim checks were done separately and are recorded in [guide sources and checks](guide-sources-and-checks.md) rather than here.

## What the checks found

| Check | Result before | Result after | What it means |
| --- | --- | --- | --- |
| Local links and anchors | 0 problems | 0 problems | The link graph was already sound; the risk was in the files this pass moved or split, and all of those were re-verified |
| Code snippets | 0 failures | 0 failures | No syntax regressions introduced by the rewrites |
| Orphans (files nothing links to) | 14 | 0 | The real finding: 13 Kobo skill and example files documented only inside a code block, and one pagination reference mentioned as plain text |
| Duplicate H1 titles | 0 | 0 | No two documents claim the same title |
| Non-conforming file names | 0 real cases | 0 | `README.md`, `SKILL.md`, `AGENTS.md`, `CONNECTORS.md`, `SECURITY.md` and `pull_request_template.md` are conventions, not violations; Arabic filenames with spaces are allowed by `AGENTS.md` |
| Files over 600 lines | 38 | 37 → 36 | Two of the worst were split — twice, in the case of the Termux and Django guides, since a 1,739-line guide cut in two leaves two large files. The UI template collections stay whole by design (see the backlog) |
| Folders without `README.md` | 34 | 34 | Every one is a `references/`, `skills/` or `guides/` folder inside a skill package, whose entry point is the parent `SKILL.md`. Left as they are, deliberately |
| Stale "current" claims ("as of 2024", old versions) | none found | — | Old versions appear only in explicitly historical guides (Windows 7, PostgreSQL 13), which is legitimate and labelled |

The audit found **no stale date claim, no broken link, and no duplicate document title**. The defects were structural: orphaned files, one file duplicated in two forms, two files too large to navigate, and one file filed under the wrong topic.

## What was changed

| Change | Files | Why |
| --- | --- | --- |
| Split the Termux encyclopedia into nine volumes | [index](../systems/termux/termux-encyclopedia.md) + [01](../systems/termux/termux-encyclopedia-01-installation-and-history.md) … [09](../systems/termux/termux-encyclopedia-09-tuning-web-and-advanced.md) | 1,921 lines in one file, 29 parts. Nothing was cut: the parts were grouped twice — first into four volumes, then into nine, because a 343–581-line volume is still not navigable. Every table-of-contents entry points at the volume that contains its part, anchor intact, and each volume gained a *current practice* section |
| Split the Django guide into six parts | [index](../backend/django/django-web-server-and-complex-logic.md) + [setup](../backend/django/django-setup-settings-and-project-layout.md), [models](../backend/django/django-models-migrations-and-queries.md), [views](../backend/django/django-views-templates-admin-and-forms.md), [auth](../backend/django/django-auth-tokens-and-background-work.md), [security](../backend/django/django-security-and-performance.md), [deployment](../backend/django/django-testing-deployment-and-advanced.md) | 1,739 lines, 20 sections. Two parts left 901- and 841-line files; six leave 289–632. Section numbers were kept, so a cross-reference to "section 14" still means the same section, and each part gained a *current practice* section |
| Merged the duplicate GitHub workflow review | [skill](../agent-workflows/github-workflow-review/SKILL.md), [checklist](../agent-workflows/github-workflow-review/references/checklist.md) | A 30-line standalone file and a 54-line skill covered the same ground. The unique method (inventory, trace one path, build gates, report checkable findings) moved into the skill as section 0, and the standalone file was removed |
| Fixed 14 orphans | [Kobo README](../agent-workflows/kobo-xlsform/README.md), [pagination](../design-and-documents/offline-html-to-pdf/references/pagination.md) | Nine skills and four examples were described in a code block but never linked, so nothing could reach them by clicking; one reference was named in backticks instead of linked |
| Moved the Android hosts file | [android-hosts-file](../networking/local-dns-and-intranet-hosting/android-hosts-file.md) | A hosts file is a local DNS override, and it sat in `routing-and-addressing` between subnetting and routing tables. It now sits with the other local-DNS material, indexed in both places it is referenced |
| Added the Syrian regulatory primary sources | [Decision 24/T](../agent-workflows/prompts/security-and-compliance/syria-decision-24-t-app-licensing-requirements.md) | Three scanned PDFs (the decision and its two annexes) were read page by page and transcribed, replacing summaries with the articles and conditions |

## Folder structure review

The tree below is the current state, with the judgement behind each folder. "Keep" means the name and scope are right and no change is worth the link churn.

| Folder | Verdict |
| --- | --- |
| `agent-workflows/` | Keep. Skills (`SKILL.md` packages), prompts by task, and roles. The one inconsistency is that some skill folders carry a `README.md` and some only `SKILL.md`; that is deliberate, since the skill spec is the entry point, and the parent index links every one |
| `ai/` | Keep. Models, prompting, local runners. Distinct from `agent-workflows/` (how to instruct an agent) and `vibe-coding/` (how to review AI output in a project) |
| `android/` | Keep. Five subfolders by concern (toolchains, compatibility, devices, signing, system images) plus the roadmap |
| `backend/` | Keep. Split by framework and concern; `apis/`, `databases/`, `security/`, `testing/` are the cross-framework homes |
| `clinical-study/` | Keep. Domain content (assessment forms, case formulation) separate from `projects/vue-clinic/`, which is the application |
| `design-and-documents/` | Keep. Now carries `arabic-typography/`; the toolkit, office documents and PDF workflows are separate concerns |
| `frontend/` | Keep. Vue and the UI template library are genuinely different things |
| `git/` | Keep. The largest folder by file count (64), all one subject |
| `hardware/` | Keep. Small and honest; `processors/` holds the CPU naming reference |
| `ide/` | Keep. Editor-specific, as opposed to `tools/` (repo tooling) |
| `learning/` | Keep. Holds the twelve-guide course, the Arabic quick start and the study notes |
| `library/` | Keep. Indexes and cross-cutting reference — this file belongs here |
| `networking/` | Keep, with the hosts-file move above |
| `operations/` | Keep. Deployment, nginx, hosting, server administration, data and reliability |
| `projects/` | Keep. Per-project material that is not general guidance |
| `software-design/` | Keep. Architecture, invariants, references |
| `systems/` | Keep. Linux, Windows, Termux, multi-boot and accounts |
| `tools/` | Keep. Repository tooling: maintenance scripts, templates, launchers, converters |
| `verification-and-recovery/` | Keep, small but distinct: durability, backups, evidence |
| `vibe-coding/` | Keep. Six checklists for AI-assisted work at project level |

Two naming observations, neither worth a rename:

- **`systems/shared-administration/`** describes three files: multiple Linux accounts, UEFI boot order, and a Windows/Ubuntu dual boot. A clearer name would be `systems/multi-boot-and-accounts/`. It was not renamed because the folder is referenced from the root index and `systems/README.md` only, and the churn would not buy clarity beyond those two places — a future pass with more changes to that folder should rename it then.
- **`tools/notes/`** holds a single file about Joplin and Markdown import. Flattening it into `tools/` would save one level and lose a category heading that is still accurate.

## Proposals considered and rejected

| Proposal | Why it was rejected |
| --- | --- |
| Move `vibe-coding/` under `ai/` | It would make "how to instruct a model" and "how to review what it produced in your project" look like one topic, and they are asked for at different moments. The three folders are cross-linked instead |
| Merge `clinical-study/` into `projects/vue-clinic/` | The study material is reusable outside that application, and the application folder is already the place where its own data schemas live |
| Merge `systems/linux/` into `systems/` | 17 guides is enough to justify a level, and every link in the repository already uses it |
| Split the UI template collections (`loaders.md` 3,237 lines, `cards/cards-17-32.md` 2,860) | They are already split by component, are pure reference with no narrative, and are navigated by the folder index. Splitting further would produce files that are harder to search, not easier |
| Rename the Arabic filename with Latin characters in it | Renaming would break external links to a note the owner reads in a specific context, for no navigational gain |

## Backlog, in priority order

1. ~~**The Termux and Django guides.**~~ **Done, 2 January 2027** — split to nine and six parts respectively, each part extended with current-version material. The lesson recorded there is now the pattern: *split until one topic per file, then extend every resulting file*, because a single cut leaves files as large as the originals. The remaining large files, in order of pain: [`frontend/ui-templates/loaders.md`](../frontend/ui-templates/loaders.md) (3,237), [`software-design/references/bash-scripting-guide.md`](../software-design/references/bash-scripting-guide.md) (1,059), [`operations/deployment/flask-windows-executable-and-auto-start.md`](../operations/deployment/flask-windows-executable-and-auto-start.md) (975), [`backend/flask/self-hosting-a-flask-web-app.md`](../backend/flask/self-hosting-a-flask-web-app.md) (902), [`frontend/vue/the-complete-vue.js-spa-development-guide.md`](../frontend/vue/the-complete-vue.js-spa-development-guide.md) (888), [`networking/telegram/telegram-reporting-system.md`](../networking/telegram/telegram-reporting-system.md) (878). Same treatment: split at a section boundary, keep the original name as the index, verify anchors, extend each part.
2. **The two Kobo packages.** `kobo-agent/skills/01–09` and `kobo-xlsform-skill/references/01–10` teach overlapping material in two packaging styles. Both were kept because they are two distributable shapes of the same skill (multi-skill agent vs single skill), but the overlap is real and one of them will drift. Decide which is canonical before adding to either.
3. **`self-signed-certificates.md` (615) and `owasp-top-10-2025-guide.md` (604)** are near the threshold; they are coherent single-topic documents and should stay whole until they grow.
4. **34 folders without a `README.md`.** Every one is a `references/`, `skills/` or `guides/` subfolder whose entry point is the parent `SKILL.md`. If the convention is ever to require a README everywhere, that is 34 new files repeating what the parent already says.
5. **YAML blocks are unchecked.** Installing PyYAML in the maintenance environment would bring 33 more blocks under the snippet check.
6. **Version-sensitive statements in older guides.** No stale "current" claim was found, but only because the guides that would have them are explicitly historical. A future pass should re-check the Play Store rules, the `unattended-upgrades` timers and the Ubuntu 26.04 material on the same schedule as the guides that carry them.

## What this audit does not cover

- **Nothing was executed.** No guide's commands were run, no server, database, phone, font or website was tested. The checks prove the documents are internally consistent and syntactically valid, not that their instructions work on a real machine.
- **The three Syrian PDFs were read as images.** The scans carry no usable text layer, so the transcription is a careful reading of rendered pages, and the translation is mine. Annex 3 was not supplied.
- **Rendering was not inspected.** Tables and Arabic text are valid Markdown; whether they look right in a particular viewer was not checked.
- **External links are not verified.** `check_links.py` covers relative links inside the repository. A dead external URL would not be caught; the guides name their sources so a reader can check them.

Sources and checks: a scripted pass over all 535 Markdown files on 2 January 2027. Counts are from that pass and the two maintenance checkers (`check_links.py`, `check_snippets.py`). Judgements about folder scope are editorial, based on reading the folder indexes and sampling the content, not on reading every file end to end.
