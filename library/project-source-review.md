# Project source reuse review

[Library](README.md) · [Tools](../tools/README.md) · [Agent workflows](../agent-workflows/README.md) · [Repeat the reuse and sync workflow](../agent-workflows/project-reuse-and-notes-sync.md)

This is the source metadata for a source-only January 2027 reuse pass across the project workspace and its immediate neighbors. Each row records a reuse decision for an instruction or shortlisted source. Project-specific policies remain with their adopting repositories. The three extracted Python tools were exercised with synthetic fixtures. Project builds, suites, migrations, live services and devices were outside the review.

## Agent instructions reviewed individually

| Source file | Reuse decision |
| --- | --- |
| Munassiq `AGENTS.md` | Read the handoff, plan and work log before changes. Adopt explicit source‑check commands in the [starter](../tools/templates/AGENTS.example.md) and extract bilingual checking separately. |
| Aqaqeer `AGENTS.md` | Preserve unrelated work, separate evidence levels and record the actual revision. Keep repository approval rules scoped to that project. |
| Aqaqeer `.github/AGENTS.md` | Confirm typed dispatch inputs, match the exact ref/run and retain first-failure evidence. The [CI provenance guide](../git/github-repository-and-ci.md) already owns this. |
| Aqaqeer `app/AGENTS.md` | Check localized resource identities and actual QA boundaries. Extend the Android tool index; retain native state, theme and wire contracts with the app. |
| Aqaqeer `assets/branding/AGENTS.md` | Keep one selected master and its provenance. Existing [artifact review](../agent-workflows/iterative-artifact-review.md) covers inspection, revisions and acceptance. |
| Aqaqeer `baselineprofile/AGENTS.md` | Keep profiling opt-in and verify inclusion in the selected artifact. No profiling workflow copied because the package, tasks and journeys are app-owned. |
| Aqaqeer `docs/AGENTS.md` | Keep a canonical document per concern and scoped evidence. Integrate with [instructions and handoffs](../agent-workflows/instructions-and-handoffs.md). |
| Clinic backend `AGENTS.md` | Keep diagnostic startup separate from schema setup and production data. Apply that distinction to the artifact verification and recovery guides. |
| Clinic frontend `AGENTS.md` | Distinguish scope, write reconciliation, accessibility and CSS cascade evidence. Existing [frontend index](../frontend/README.md) and [durable writes](../verification-and-recovery/durable-writes-and-offline-recovery.md) cover the portable portions. |
| Mukhtabir Android `AGENTS.md` | Separate local and hosted execution scope and preserve matching-client policy in the adopter. Existing [Android workflow adoption](../git/github-actions/android-kit/README.md) covers the generic setup. |
| Mukhtabir Android `.github/AGENTS.md` | Record dispatch identity before retry and distinguish missing evidence from failure. Reused the existing [CI provenance guide](../git/github-repository-and-ci.md). |
| Mukhtabir backend `AGENTS.md` | Trace capability, scoping, ownership, omission and clearing through callers. Incorporated omission and explicit clearing in the import guidance. |
| Mukhtabir backend `Agents.md` | Keep platform and source review distinct from deployed storage, schema and runtime validation. Existing [handoff](../agent-workflows/instructions-and-handoffs.md) covers this; startup rules stay local. |
| Mukhtabir backend `import_data/AGENTS.md` | Preserve original source, stable identifiers and item-level review provenance. Existing [import design guide](../operations/data-and-reliability/data-imports-and-editorial-provenance.md) already carries these practices. |
| Mukhtabir frontend `AGENTS.md` | Preserve the worked draft and reconcile uncertain mutations. Reuse the existing [durable write guide](../verification-and-recovery/durable-writes-and-offline-recovery.md). |
| Mukhtabir frontend `Agents.md` | Check asynchronous ownership, pending writes, themes and Arabic display against real callers. Retain the frontend-specific architecture and commands in the source project. |
| Munawib `AGENTS.md` | Preserve partial checks and qualify evidence against the exact source and execution scope. Covered by the [handoff guide](../agent-workflows/instructions-and-handoffs.md). |
| Munawib postponed shared-kit `Android/AGENTS.md` | The [Notes workflow kit](../git/github-actions/android-kit/README.md) already carries the portable contract. Historical staging copies and receipts were not promoted. |
| Musajjil `AGENTS.md` | Keep shared Gradle tools and per-checkout work isolated. Use the existing [shared-toolchain guide](../android/build-and-toolchains/android-toolchains-shared-sdks-and-gradle-caches.md). |
| Notes `AGENTS.md` | Retain synthetic examples, verify links/snippets and consolidate the audit into the existing maintenance guide. |
| Notes Android kit `AGENTS.md` | Keep the kit portable and preserve its opt-in execution and signing contracts. No kit workflow change was needed. |
| Notes Kobo agent `AGENTS.md` | Leave the distributable package entry point intact. Its folder defines its own skill-loading instructions. |
| Shared Android workstation `AGENTS.md` | Toolchain and cache paths belong in workstation records. Reuse the existing shared-toolchain guide. |

## Selected scripts, configuration and guides

| Source file or family | Decision |
| --- | --- |
| Munassiq `operations/scripts/check_android_source.py` | Extracted resource parity into [the offline Android checker](../tools/android/string-locales.md). Manifest and build-variant policies stay with the application. |
| Munassiq `docs/catalog-import/listings-template.csv` | Replaced the project schema with a synthetic [contributor CSV example](../tools/data-import/README.md) that runs offline. |
| Munassiq `docs/catalog-import/listings-template.md` | Kept the shared-field and row-type pattern in the [import guide](../operations/data-and-reliability/data-imports-and-editorial-provenance.md). |
| Munassiq `docs/catalog-import/listings-template.xlsx` | Kept workbook-specific presentation in the application. The reusable contract is text so it can be reviewed and copied. |
| Munassiq `docs/catalog-import/conversion.md` | Reused the requirement to keep uncertain rows and exact source locators visible before import. |
| Munassiq `operations/scripts/backup_data.py` | Integrated snapshot and manifest practices into the [restore guide](../operations/server-administration/backup-strategy-and-restore.md). Runtime schema and credential exclusions stay application-owned. |
| Munassiq `operations/scripts/check_recovery.py` | Integrated the disposable-runtime pattern into recovery guidance. Retained the app's Django test selection locally. |
| Munassiq `docs/backup-restore.md` | Kept the current restore checklist and privacy journal with the project. Its portable recovery rehearsal is in the restore guide. |
| Munassiq `docs/locations.md` | Stable upstream IDs and attribution are already in the import provenance guide. Geography and named records stay with the app. |
| Munassiq `.github/scripts/check-ci-policy.py` | Reviewed the policy boundary. The existing kit and workflow review material cover manual dispatch. The exact branch, inputs and job set remain repository-owned. |
| Munassiq `.github/scripts/android-artifact.py` | Identified the separation between metadata/checksums and signing. The [artifact verifier](../tools/release/artifact-verification.md) can check already-downloaded bytes offline. |
| Munassiq `.github/ci-tools.json` | Retained pins in the repository that consumes them. The generic Android kit already includes a configurable manifest. |
| Munassiq `docs/git.md` and `docs/release.md` | Kept dispatch, release and signer decisions with the app. Linked the existing CI and signing guides instead of importing release settings. |
| Aqaqeer `.github/scripts/ci_yaml.py` and `check-ci-policy.py` | Workflow parsing already has a [portable helper](../git/github-actions/tools/ci_yaml.py). Project-specific assertions stay with the workflows. |
| Aqaqeer `tools/sign_debug.py` and `tools/sign_release.py` | The [existing signing helper](../tools/android/sign_apk.py) is the general entry point. Production and debug signer boundaries are adopting-project configuration. |
| Aqaqeer `docs/ci-free-tier.md` and `docs/release.md` | Retained repository-specific cache, runner, signing and version choices. Notes already covers workflow costs and opt-in releases. |
| Clinic backend `scripts/verify_archive.py` | Extracted artifact identity and source checks into a [read-only verifier](../tools/release/artifact-verification.md) that works before unpacking. |
| Clinic backend `scripts/runtime_smoke.py` | Kept disposable post-extraction checks in the release guide. Application endpoints, fonts and settings stay in their repository. |
| Clinic backend `docs/bundles.md` | Kept portable-versus-production configuration and exact backend/frontend release provenance. Refer to the existing [Windows packaging guide](../operations/deployment/windows-packaging.md) for the generic packaging steps. |
| Clinic backend `docs/operations.md` | Recovery and runtime isolation inform the backup guide. Actual controls and storage remain local. |
| Clinic frontend `docs/ui.md` | CSS ownership and localized layout checks are already in the [frontend index](../frontend/README.md). Preserve this app's cascade and feature paths. |
| Muarrif `README.md` | Adopted the contributor preflight ideas around hidden rows, numeric identifiers and formula results. PDF layout and packaging details stay with the project. |
| Muarrif `workbook_checks.py` | Reused bounded input and safe diagnostics. Its private workbook-reader internals stay with their pinned dependencies. |
| Muarrif `data_tools.py` | Reused the review policy for ambiguous columns and candidate matches. Column aliases and personnel mappings stay project-owned. |
| Muarrif `tk_display.py` | Identified platform-specific Arabic display handling. Kept widget adapters with their GUI rather than copying the dependencies. |
| Mukhtabir Android `.github/scripts/emulator_evidence.py` | Existing workflow kit covers device and case evidence. Real package names and exact selections stay project-owned. |
| Mukhtabir backend `docs/contracts/writeRecovery.md` | The existing durable-write guide covers idempotency, scoped receipts and uncertain outcomes. Keep specific endpoints and headers with the server. |
| Mukhtabir backend `docs/reusable-skills/` | Existing Notes guides cover extraction and editorial provenance. The source skills' specialist subject and datasets stay in the original repository. |
| Mukhtabir frontend `scripts/eslintAccessibility.js` and `docs/guides/UI_CONVENTIONS.md` | Retain lint rules with the Vue parser that interprets them. Existing accessibility guidance remains the portable review entry point. |
| Munawib `docs/guides/desktop/windows-exe.md` | Windows packaging is already covered. Do not copy patient samples, report layouts or version reservations. |
| Munawib postponed shared kit `Android/starter/` | Use the maintained Notes Android kit in preference to the old staging snapshot. |
| Musajjil `docs/ANDROID_PLAN.md` | Reused blank versus clear, zero preservation, preview and external-ID matching. Leave policy, role names and retention counts stay with the app. |
| Musajjil `docs/ANDROID_SCREEN_FLOW.md` | Kept app navigation and feature designs local. The reusable QA material is already in [native UI checks](../android/devices-and-ui/native-ui-and-device-checks.md). |
| Musajjil `docs/PYTHON_LOGIC_REVIEW.md` | Carried uncertainty and transactional preview lessons into the import guide. Project defects, old module paths and date examples are historical source evidence. |
| ProjectsParser `README.md`, `cli-parser.py`, and `parser.py` | The current [source packet utility](../agent-workflows/source-review-packets.md) covers scoped extraction. Full-content exports and reconstruction remain in the experimental source. |

Top-level routing and local service launchers were considered as environment-bound candidates. Existing networking guides own their portable procedures. Asset collections, backups, credentials, private runtime data and generated outputs were excluded. The Malaffi sibling exposed no standalone reusable source outside its server folder, and the adjacent experimentation folder provided a source-packet reference already integrated in Notes.
