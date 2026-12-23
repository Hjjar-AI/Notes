# Android workflow catalog design

- [3. Suggested workflow catalog](#3-suggested-workflow-catalog)
- [4. Design each workflow](#4-design-each-workflow)

These are design options from the 15 November 2026 guide. The individual patterns describe possible responsibilities and outputs. The kit index describes what each shipped template actually does. For example, 08 ships unsigned package inspection, 09 and 14 ship retention previews, and 10 and 11 ship signing without publication. [Installable workflow catalog](../README.md#workflow-catalog)

## 3. Suggested workflow catalog

| Number | Suggested name / filename | Primary purpose | Typical outputs | Sensible initial trigger |
| --- | --- | --- | --- | --- |
| 00 | Workflow syntax — `workflows.yml` | Validate YAML, expressions, shell and repository CI rules | Validation log and policy report | Manual; later PR |
| 01 | Repository integrity — `repository.yml` | Inspect allowed source/configuration and local documentation links | Redacted findings and summary | Manual; later PR |
| 02 | Dependency vulnerabilities — `dependencies.yml` | Query resolved production/build dependencies against advisories | Inventory, findings, exception disposition | Manual; later controlled schedule |
| 03 | Tests and compilation — `verification.yml` | Compile intended variants and run existing JVM selections | JUnit XML, HTML reports, optional coverage | Manual; later PR selection |
| 04 | Android quality — `quality.yml` | Android lint with an explicit source/variant scope | Lint XML/HTML and command status | Manual; later PR |
| 05 | Security analysis — `security.yml` | CodeQL or another deliberately selected code scanner | Code-scanning results and diagnostics | Manual; later approved PR/schedule |
| 06 | Debug APK — `android.yml` | Produce a clearly identified preview | APK, checksum and build receipt | Manual |
| 07 | Emulator with visual evidence — `emulator.yml` | Run selected device checks and collect useful visual evidence | Per-case results, PNGs, clips, logs, provenance | Manual |
| 08 | Release output and startup — `release.yml` | Inspect the shrunk release and check its startup | Unsigned inspection APK, mapping, package/startup reports | Manual |
| 09 | Clear workflow runs and logs — `cleanup-evidence.yml` | Preview or remove eligible completed CI runs | Selection and cleanup summary | Manual preview first |
| 10 | Debug distribution — `publish-debug.yml` | Sign with the permanent debug identity and optionally publish | Verified signed preview bundle and optional Release | Manual |
| 11 | Production distribution — `publish-release.yml` | Sign the intended production artifact and optionally publish | Signed APK/AAB, mapping, receipt, distribution result | Manual with appropriate protection |
| 12 | Build tooling — `build-tooling.yml` | Check wrapper/version preservation and cache behavior | Configuration/cache/dry-run logs | Manual |
| 13 | Secret history — `secret-history.yml` | Scan the intended fetched Git history for credentials | Public counts; protected private investigation data | Manual |
| 14 | Debug Release cleanup — `cleanup-debug.yml` | Retain recent debug distributions and remove only owned older ones | Preview/deletion/retention summary | Manual preview first |
| 15 | Tool-update proposals — `actionlint-updates.yml` | Propose reviewed updates for tools not otherwise maintained | Proposed patch and upstream metadata | Manual; later notification schedule |

Workflow 00 can be part of 01 or 04. Workflows 06 and 10 can share a builder. Workflows 10 and 11 can call a reusable signing/publishing workflow while retaining separate keys and environments. Keep one maintained implementation of shared behavior rather than copying long shell bodies between files.

## 4. Design each workflow

### 00 — Workflow syntax and CI policy

Use a workflow-aware validator such as actionlint alongside parsing. A generic YAML parser alone cannot verify GitHub expressions, action inputs or shell semantics.

Validate the rules the repository actually adopted: allowed triggers/runners, action commit pins, timeout limits, required input defaults, permissions, artifact retention, job dependencies and referenced local actions. Inspect composite actions recursively. Reject duplicate mapping keys; ensure the parser handles the workflow key `on` correctly rather than silently treating it as a YAML 1.1 boolean.

Pin downloaded validator archives and verify their checksums before execution. Pin parser dependencies with verified hashes where applicable. Distinguish parser success, workflow-aware validation and GitHub server acceptance. Updating a tool's pin is a reviewed source change, not a reason to install an unverified latest binary during every run.

### 01 — Repository integrity

Useful checks include source/configuration parsing, required files, documentation links/anchors, wrapper checksum configuration and selected credential patterns. State whether the checker examines tracked files, the index, current working-tree contents, a commit range or outgoing commits; these are different scopes.

Do not follow links or symlinks into private machine state, signing directories, databases or unrelated repositories. Review binary assets separately. Report credential rule/path/line without printing matched values. Pattern matching cannot prove the absence of arbitrary passwords or historical leaks.

If local policies exclude tests, migrations or private fixtures, preserve those exclusions and record their impact. A pre-push hook may reuse the checker, but its scope must be clear: checking the working tree does not validate every pushed commit. Hooks are local convenience controls and can be bypassed; server-side policy is separate.

### 02 — Dependency vulnerabilities

Inventory **resolved** versions, including relevant production runtime configurations, build plugins and processors actually used by the project. Declared dependency text alone misses transitive dependencies and resolution decisions. Add test dependencies only when they are in the authorized scope.

Fail on unresolved configurations, empty required scopes, incomplete API responses and unhandled pagination. Record exactly which configurations were included. An advisory exception should identify a specific component/version/advisory, explain the decision and expire. A failed advisory request is not a clean scan.

This workflow should report and triage; dependency upgrades belong in a separate reviewed change. Coordinate scanning does not identify every embedded native component or undisclosed vulnerability. [OSV's API](https://google.github.io/osv.dev/api/) is one source for version-based advisory queries.

### 03 — Tests and compilation

Provide explicit operations for debug compilation, release compilation, JVM tests and a combined selection when useful. Use real module/variant/task names. An app with no flavors does not acquire `standard` or `demo` variants merely because a reference workflow has them.

Retain JUnit XML and useful HTML reports. Include selected case counts, failures, skips and the revision/environment when actually known. Missing instrumentation, zero discovered cases or an interrupted runner must not become a test pass. JVM UI tests, device instrumentation and human accessibility checks establish different things.

Coverage needs compatible instrumentation/report configuration, not a made-up Gradle task name. Define its denominator and exclusions. Inspect existing test contracts before adding cases; a workflow definition cannot create meaningful behavioral coverage on its own.

### 04 — Android lint

Select the variants and source sets intentionally. If the purpose is production-only lint, configure that through the AGP version's supported lint API; do not merely label a broader task production-only. If test lint is wanted, declare it separately.

Retain machine-readable and human-readable reports and preserve command exit codes. Document baselines and intentional suppressions. Do not silence a new finding by rewriting a baseline without reviewing the defect.

Workflow syntax lint and Android lint are separate checks. A YAML validator does not analyze application resources or Kotlin, and Android lint does not validate the surrounding GitHub permissions or shell code.

### 05 — Security analysis

Choose languages that exist in the repository. A Kotlin application may also contain Python tooling and Actions YAML; those are different analysis targets. For a compiled-language CodeQL configuration, use a compatible supported extraction mode and ensure the selected compilation actually executes. Restoring compiled outputs is not equivalent to extracting newly compiled code.

Scope write permission to the result-upload job. Do not give a scanner production signing secrets. Review the enabled query suite, analysis scope and any required licensing/feature settings. Scanner availability and results must be verified for the actual repository.

Static findings require triage. A successful analysis run is not proof of secure authentication, cryptography, authorization or runtime concurrency. See [CodeQL advanced setup](https://docs.github.com/en/code-security/code-scanning/creating-an-advanced-setup-for-code-scanning/configuring-advanced-setup-for-code-scanning).

### 06 — Debug APK

Build the intended debug variant once, discover fresh outputs from the build's actual directory, and retain the APK with package/version/signer/source information. An all-purpose `build` command may run much more than packaging; use the smallest appropriate task.

Decide whether the preview uses an ephemeral runner debug signer or a permanent shared debug identity. Both are useful, but they have different update behavior. Clearly label preview artifacts so people do not mistake them for production releases.

Prefer separate application IDs for preview/demo and production when the product needs coexistence. That is an application design decision, not a CI-only rename. If IDs are shared, explain signer conflicts and preserve existing installed data rather than uninstalling to force an update.

### 07 — Emulator with visual evidence

This workflow is valuable independently of permanent signing keys. It can build an application/instrumentation pair, launch a fresh hosted AVD, run selected device cases, capture screenshots/recordings and retain ownership/provenance evidence.

Select API levels based on supported devices and actual risks: a minimum-supported boundary, a representative deployed version, current platform behavior, or a regression boundary. A small justified matrix is usually more useful than an expensive unbounded one. Serialize emulator jobs initially and record the image/architecture/profile.

Separate a startup/visual-capture selection from a real instrumentation suite. Do not invent runner classes, method names or empty-success placeholders. If product-specific tests do not yet exist, ship the useful capture infrastructure with an explicit coverage limitation. Application-specific assertions can be added through a separately scoped milestone.

Per-case results should distinguish passed, failed, skipped, timed out, not discovered and not executed. A missing required screenshot/recording or ambiguous cleanup must be visible in the result. See [section 11](04-emulators-and-evidence.md#11-emulator-evidence-and-device-ownership) for the operating contract.

For an instrumentation selection, verify the test APK's actual application ID, target package, runner and compatible signing identity. Do not assume that appending `.test` or naming a runner in Gradle proves that a runnable test package exists.

### 08 — Release output and startup

Release shrinking, resource removal and signing-related packaging can differ from debug builds. Inspect the actual release APK rather than assuming a successful debug run covers it.

Check package/version/SDK, debuggability, merged permissions/components, backup/network policy, public assets/resources, alignment and the native-library/ABI contract. Compare with this application's requirements. A blanket ban on cleartext traffic from another project may contradict a legitimate configurable private-network policy; any permissive policy still needs its own security review.

Use an isolated throwaway signer for an otherwise unsigned minified startup copy if needed. Keep that copy out of production distribution assets. Observe real launch/process survival and intended visible content; a launcher command returning zero alone is weak evidence. Preserve shrinker mapping and package inspection results. [APK Analyzer](https://developer.android.com/tools/apkanalyzer) and [apksigner](https://developer.android.com/tools/apksigner) provide relevant inspection tools.

### 09 — Completed-run cleanup

Offer preview first, an explicit scope and a bounded age. Define whether age means creation, completion or last update; using last update can retain a recently rerun old build. If a zero-day clear-all option exists, explain that it still preserves active and otherwise ineligible runs.

Run deletion includes attached CI evidence and APK artifacts, not merely console logs. Keep needed release/failure evidence before deleting its run. Preserve active/current runs and separate GitHub Releases, repository files, tags and caches unless their deletion is explicitly a different feature.

Snapshot pagination before deleting so the cleanup does not shift its own listing. Reread identity/status/attempt/update information immediately before mutation. Confirm absence with reads; a lost response is not permission to blindly repeat DELETE. A schedule should be enabled only after retention and ownership rules have been reviewed in preview.

### 10 — Permanent debug distribution

Use a stable debug identity when users need previews to update one another. Separate the unsigned/ephemeral build job, protected signing job and optional publisher. Bind artifact transfer to the intended repository, source revision, run and attempt.

Useful publication choices are `artifact`, `draft`, `prerelease` and `release`. Make their differences visible. An artifact-only default is convenient while signing and release configuration are being established. Debug distributions should normally avoid becoming the repository's production latest Release.

Retain the public certificate fingerprint, package/version, checksums and source/run receipt. If a later cleanup will delete these distributions, create an explicit ownership marker now; a `debug-` tag prefix alone is not enough evidence of ownership.

### 11 — Production distribution

Build the intended production source, inspect it, sign with the required identity, verify the output, then publish only the explicit selected mode. Production publication deserves its own trusted environment and least-privilege token/job boundaries.

For direct APK distribution, retain the certificate fingerprint, checksum manifest, version/source receipt and shrinker mapping. For Play distribution, distinguish the upload key from the app signing key and use the approved Play App Signing/upload process. APK and AAB signing/verification commands are not interchangeable.

Never silently replace an existing version tag or Release on a retry. Verify what reached GitHub or the store after an uncertain response. A release candidate should identify required matching backend/client deployment when the app has shared contracts. Signing success alone does not establish an installed update or compatible server behavior.

### 12 — Build tooling and caches

Use this workflow to answer narrow tooling questions: whether the pinned wrapper starts, non-packaging commands preserve the version counter, an intended configuration cache is reused, or output lookup follows the selected build directory.

A reasonable configuration-cache check runs the same non-packaging task twice and requires actual reuse on the second invocation. A packaging dry-run can check task selection without producing a distribution. Preserve version state before/after and retain both logs.

Keep configuration-cache reuse, dependency-cache reuse, build-cache hits and performance measurement separate. A saved cache is not proof of a later hit; a hit is not proof of offline completeness. Cross-account locking, Windows behavior and concurrent version reservation need their own deliberate verification.

### 13 — Secret history

Current-tree pattern checks cannot find every removed credential in history. A dedicated history scan should use the intended fetched refs and disclose exclusions. A shallow checkout is not a full-history scan; even a full fetch does not include every unreachable object or external fork.

Pin and verify the scanner. Avoid sending matched secret values, token-bearing URLs, raw source excerpts or sensitive reports to public logs/artifacts. Public output can show a finding count and a private investigation requirement. Clearly distinguish a clean selected scope from an incomplete scan or excluded paths.

If a credential was exposed, rotate/revoke it through the owner's process. Deleting a log or rewriting history does not revoke the credential. History rewriting is a separate coordinated operation and should not happen automatically as scanner remediation. [Gitleaks](https://github.com/gitleaks/gitleaks) is one possible scanner; its scope/configuration still needs review.

### 14 — Debug Release and tag cleanup

This is different from 09: it removes selected distribution entries/assets and, optionally, their owned tags. Require a preview and explicit age/keep policy. Preserve production Releases, drafts, immutable Releases, foreign/manual entries and a minimum recent set.

Prove ownership through several fields: repository identity, dedicated tag pattern, producer marker, run/attempt/source, author and expected tag target. Recheck the Release body, asset identity, update timestamp and tag object before deletion. Retain a tag if deleting its Release is uncertain.

Use a mutation plan that cannot wander into production namespaces. Annotated and lightweight tags require different handling. Serialize cleanup with the relevant publisher and recognize that API read/delete operations cannot form an atomic transaction with outside actors.

### 15 — Tool-update proposals

Some downloaded tools are not covered by the repository's ordinary dependency bot. A maintenance workflow can query the official stable release metadata, compare semantic versions and produce a proposed checksum-pin patch.

Require a trustworthy upstream digest or an explicitly reviewed verification process. Do not download and execute an unreviewed candidate merely to decide whether to trust it. Reject unintended downgrades and prereleases when stable-only policy applies.

Retain a reviewable patch and a short explanation. Applying it, creating a PR, merging it and executing the new tool are separate actions. Keep unchanged proposals empty and explain that no newer supported version was found.

### Optional workflows beyond the catalog

| Additional workflow | Add when it answers an actual project need |
| --- | --- |
| Performance / baseline profiles | Stable, representative scenarios and controlled devices exist; separate generation, measurement and claimed improvement. |
| Store internal-track delivery | Play is a real distribution channel with scoped credentials, version/signing policy and rollback/rollout ownership. |
| SBOM / third-party notices | Shipping component/license inventory is needed; reconcile resolved and bundled components rather than copying another app's notices. |
| Dependency verification / locking | The project has adopted reviewed checksum/lockfile maintenance; do not silently rewrite dependency state during ordinary checks. |
| Size / reproducibility comparison | Known source/toolchain inputs and a meaningful baseline exist; distinguish archive/signing metadata differences from code differences. |
| Artifact attestation | Consumers have a defined provenance-verification process; an attestation does not replace signature/update or functional acceptance. |

These additions should have their own owner, inputs, cost and evidence contract. A comprehensive architecture does not require enabling every optional integration.
