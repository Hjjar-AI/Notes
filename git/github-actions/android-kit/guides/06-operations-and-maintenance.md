# Operations and maintenance

- [1. Choose a starting scope](#1-choose-a-starting-scope)
- [16. Operating playbooks](#16-operating-playbooks)
- [17. Troubleshooting](#17-troubleshooting)
- [18. Adapting the architecture to another project](#18-adapting-the-architecture-to-another-project)

## Roll out by capability

| Phase | Workflow or action | Exit evidence |
| --- | --- | --- |
| Source | Local schema check, 00, 01 | Default-branch source, pins and job definitions review cleanly |
| Build | 03 compile-only, 04 lint, 06 one APK | Pinned SDK and wrapper work. Expected package and reports match |
| Wider verification | 03 JVM, 07 lower or upper API, then remaining selections | Results recorded per module and API with exact variant/fixture |
| Supply chain | 02, 05, 13 | Selected scopes and privacy reviewed. Eligibility and uploads confirmed |
| Delivery | 08 then 10/11 artifact-only | Signed artifact binds exact build and known signer. Device update acceptance recorded separately |
| Maintenance | 09, 12, 14, 15 | Preview, tooling and pin-review limits documented. Cleanup and publishing remain project decisions |

Start with one authorized operation and keep its run ID. If several jobs are scheduled, check GitHub’s queue and available resources so one does not displace the pending evidence of another. Validate the configured GitHub inputs with a source review before clicking Run. Some CLI and editor flows dispatch as soon as inputs are completed. Closing a prompt or running a CLI command to inspect options should not trigger a run.

Record dispatch time in UTC, workflow/ref, the expected full source SHA and the exact submitted inputs. Prefer a returned run ID when the dispatch interface supplies one. Otherwise reconcile bounded run listings by repository, workflow, event, time, ref, SHA and available input evidence. An initial listing that still shows an older run is not proof the dispatch failed. Multiple matches, lookup errors or an unconfirmed dispatch remain uncertain; do not dispatch again merely to obtain a newer list entry. For an existing run, distinguish a rerun of its original source from a new dispatch that selects a repaired commit.

Before automating CLI calls, check the installed tool's supported options and response shape. Keep pagination complete and validate every returned page; do not assume a newer convenience flag is available on an adopting workstation. Keep tokens and signed download URLs out of receipts and diagnostic output.

Before making an automated check required, verify it appears for all intended PRs and returns a useful status for changed and unchanged files. Manual workflows are operator tools. Decide how PR branch protection, skipped paths and draft PRs should behave before tying them to merge requirements.

## Diagnose the first failed boundary

| Symptom | Inspect | Next authorized check |
| --- | --- | --- |
| Workflow missing or skipped | Default branch contains file, Actions enabled, inputs and repository variables, selected ref | Source rerun or correctly scoped new dispatch |
| Workflow queued or cancelled | Preview time, concurrency group, pending replacement, runner and account quotas | Resume only the needed workflow when resources allow |
| Dependency fails before compilation | Wrapper pin, developer SDK/JDK vs runner, repository auth and 429 evidence | Resolve the precise setup/download issue |
| Cache hit but dependencies download again | Restored key, producer job, missing coordinate, selected task scopes | Prefer a successful snapshot from the same build workload when a different producer caused the gap |
| SDK setup appears to download everything | Metadata checks versus package installation, image cache key/API/target/ABI | Check real transferred packages and cold-miss status |
| Cache entries disappear or restore slowly | Shared storage usage, independent rolling snapshots, image size and last access | Reduce redundant caching within the existing allowance; do not silently raise billing limits |
| Gradle exits zero without reports | Task selected actual suites, report output namespace, XML shape and globs | Correct scope and repeat one affected operation |
| Artifact absent | Task exit, upload filter, path, job skip/cancel and expiry | Reconcile producer job before signing or publication |
| Same business step counted twice | Parameterized inputs, repeated flavor or API invocations, aggregate versus individual XML | Update evidence labels and case selection |
| APK installs on only one API | Packed min SDK, ABI, manifest and test environment | Inspect APK and run only the affected API |
| Boot passes but marker never found | Locale, launcher component, first-run fixtures, data state and UI hierarchy | Use synthetic private diagnostics at the failing boundary |
| Device instrumentation emits no results | Install and launch receipts, output transport and phase timeout | Preserve partial output, then repair one bounded launch path |
| CodeQL job green but sources absent | Extraction log, compile tasks, cache behavior and actual languages | Run revised production extraction after review |
| Signing rejects expected certificate | Keystore scope, alias, independent fingerprint, pinned SDK and input artifact | Verify public certificate receipt and run affected signing path |
| Release API response lost | Live tag, Release, asset IDs and hashes | Read-only reconciliation before any new write |
| Retention preview unexpectedly empty | Updated timestamp, ownership marker, tag type, bot, permissions, listing bounds | Confirm eligibility. Preserve unknown resources |

Never treat a GitHub CLI error as evidence that a resource does not exist. Distinguish a clean query, permission failure, transient network failure and missing result. An action version upgrade or GitHub runner image change can alter both execution and diagnostics. Check the original attempt before weakening guards.

If a source update makes queued or running work obsolete, identify the owned affected run and preserve its completed results and interruption/cleanup state. Within the operator's cancellation authorization, stop only work that no longer answers a useful question. Keep independent useful jobs and passes; a whole-run cancellation can discard a needed later job. Resume with the corrected smallest selection after the update is ready.

## Explicit initial-sequence reset

An initial reset is an exceptional owner-authorized operation, not recovery from a failed build or a way to fill gaps. Agree the intended next displayed version/code and the exact local counters and remote reservation records in scope. Reconcile installed/distributed versions, store uploads and retained higher-version downloads before asserting that a lower code has no update impact. A claim that no copies are installed does not inventory every distribution channel.

1. Prevent competing packaging/reservations for the operation using the project's coordination method. A one-time active-run listing is a snapshot, not a lock; local tooling must not race a hosted allocator.
2. Preserve original counter values, ref/object identities and source/artifact associations in a recoverable receipt. If a namespace or numeric sequence will be reused, record a sequence identity so historical receipts cannot be confused with new reservations using the same name/code.
3. Apply only the explicitly authorized reset against the reviewed identities. Keep unrelated Releases, artifacts, commits, caches and keys outside its scope. Preserve the counter's normal locking mechanism. Stop and reconcile on changed identities, a failed lookup or an uncertain/partial mutation rather than replaying a broad deletion.
4. Verify the resulting local and remote state and a read-only next-code calculation. Do not consume the initial code with an unrequested verification build. Retain the before/after receipt and explain which old records remain historical evidence. Resume normal monotonic allocation after the reset; this exception does not authorize future resets.

The shared kit supplies no reset command, destructive default or reset workflow. Keep any implementation with the adopting project's approved version authority and operational record.

## Update pins and templates

1. Observe the installed target’s current SHA, workflow set and local edits. Keep the project’s workflow IDs, variant selectors and report scopes. Use the installer for new files and a deliberate merge for existing adaptations.
2. Review the upstream change, including hardening defaults, required runner/Node versions, action inputs, caches and artifact compatibility. Compare the exact release commit and follow new security advisories.
3. Pin each updated action to the reviewed full SHA. Pin standalone tools to the exact archive checksum for the target platform. Any pin change needs its upstream release/checksum record. An available stable release is a candidate for review.
4. Validate YAML and action syntax, local composite references, shell syntax and repository links. Check negative cases for selector values, role/ref guards, missing XML, artifact provenance and failed ownership lookup.
5. Re-run the smallest hosted capability the change can affect after approval. Keep source and hosted verification as separate records. A publication, key rotation, app version, cleanup policy or runner change belongs to the adopting project’s owner.
6. Consider grouped Dependabot proposals using the [example config](../snippets/dependabot.example.yml). Review the entire group and its risk. Keep approval for merges explicit where the project requires it.

### Inspect cache usage without deleting it

From the adopting checkout, these read-only commands show total bytes, entry count and individual snapshots:

```sh
gh api repos/{owner}/{repo}/actions/cache/usage
gh api --paginate 'repos/{owner}/{repo}/actions/caches?per_page=100' \
  --jq '.actions_caches[] | {key, ref, size_in_bytes, last_accessed_at}'
```

Usage fields are `active_caches_size_in_bytes` and `active_caches_count`. Divide bytes by 1,000,000,000 for decimal GB, or by 1,073,741,824 for GiB, and label the unit. For an estimate of remaining space, subtract the reported bytes from the effective repository allowance using the same units. Check the effective limit in the repository settings and expect writes or evictions to change the result. Record restored keys, cache transfer size and build time separately when judging savings. Cache storage and retained APK/report artifacts have separate allowances. A listing limit can omit entries; use pagination when auditing the full inventory. Cache deletion needs its own approval and must not be used as the routine cure for a missing artifact inside an otherwise useful snapshot. [Cache REST API](https://docs.github.com/en/rest/actions/cache).

## Store configuration decisions with the project

Use a short work plan for remaining activities and a separate verification record for completed checks. Link each result to its exact source and environment. To support interruption and recovery, keep original failure evidence until a resolving pass is observed. Retain only necessary original outputs with their visibility and expiry. Keep the receipt with the exact run and link the detailed build, device, signing and retention evidence in the related guides. Include the observed runner image and Gradle, AGP, Java and SDK versions, plus the human acceptance, distribution or rollout decision and approver when those are part of the evidence.

Before cleanup, follow the result, manifest and document references to identify the public evidence still needed: useful previews, source/artifact/device provenance, resolving results and original per-case failure/interruption evidence. Copy it to the approved destination and verify recorded hashes before deleting the hosted source. Exclude protected credentials and private raw reports from public manifests and hashes. Keep the cleanup result separately from the preserved case outcomes; removing hosted evidence does not erase its known failure or convert a missing case into a pass.

### Keep a small local evidence store

- Use a checked/open verification checklist for the current gates. Summarize earlier passes by revision or environment and give readers one lookup entry point for local evidence. Keep the detailed paths and public checksums in the evidence index.
- For lossless compression of large public artifacts such as R8 mappings, verify the decoded SHA-256 against the original before removing the raw copy. Record both hashes and check that lookup by the original path reaches the compressed file.
- Retire public files only within the approved scope. Record the original path, run/revision, public hash, reason and confirmed removal. When a later fix is the reason, prove a matching pass in the affected environment and identify its run and revision. Preserve unresolved failure evidence, needed signed update baselines, and unique tooling.

At handoff, reconcile current HEAD and pending edits, completed gates, retained passes, actual remaining work, scoped authorizations and candidate source/version. Remove obsolete next-step instructions. After the last edits, refresh hashes for mutable public records and verify their references. Explain applicability across revisions and keep unavailable environments explicit.

Use the general library’s existing signing, Actions and toolchain guides for workstation and key-management details. This kit gives the installed repository its own runtime and evidence contract.

## 1. Choose a starting scope

Start with the workflows that answer a real question about the application. A large collection of unexecuted YAML files provides less confidence than a small set with reliable results and useful failure reports.

| Stage | Suggested scope | Evidence before expanding |
| --- | --- | --- |
| Foundation | 00 workflow validation, 01 source integrity, 03 compilation/JVM, 04 lint | Valid configuration; correct task names; useful reports from an actual selected run. |
| Usable preview | 06 debug APK, 07 emulator capture | APK identity and signer recorded; fresh owned emulator can reach the intended screen; evidence uploads successfully. |
| Release confidence | 08 minified release inspection/startup, 10/11 signing and publication | Correct production manifest/resources, signer continuity, version policy and recoverable release process. |
| Security and maintenance | 02 advisory review, 05 CodeQL, 09 run cleanup, 12 cache/tooling checks, 13 history scan, 14 debug Release cleanup, 15 tool-update proposals | Known permissions, scope, storage cost, ownership rules and failure behavior for each activity. |

For a small repository, begin manually. Once the checks are dependable, inexpensive source checks and a bounded JVM selection can become pull-request checks. Keep privileged signing, publication, destructive cleanup and expensive device campaigns separately selectable. A team with an established CI policy may choose automatic checks earlier; manual-only is a rollout choice, not an Android requirement.

Before configuring runners, inspect repository visibility, organization policy, spending settings, included resources and security-feature eligibility. Do not assume that a runner label proves a job is free, or that a setting copied from a public repository fits a private one. Avoid accidental paid larger runners and uncontrolled matrices. Consult [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) for current account-specific rules.

## 16. Operating playbooks

### First repository setup

1. Inventory current Gradle modules, variants, toolchain, version behavior, signing channels and output paths.
2. Select the initial workflow set and define each operation's inputs/results/side effects.
3. Prepare shared setup, source guards, helper contracts and public/private output separation.
4. Validate source/YAML/shell and review permissions without running a build as an accidental side effect.
5. Commit/push through the project's normal review policy. Make manual definitions available on the default branch.
6. Run one explicitly selected source check, then one bounded compilation/test/package operation when authorized.
7. Inspect actual logs and artifacts, including a failure path and missing-prerequisite behavior.
8. Add emulator evidence, signing/publication and cleanup progressively after their prerequisites are ready.

### Produce a preview

Choose variant, package, version policy and signer channel; build once; verify package/checksum/signer; retain the receipt; distribute through the selected artifact or Release mode. A public ephemeral debug APK is a preview, not a continuity guarantee for existing users.

### Produce a production candidate

Select the intended revision/version and required evidence; build and inspect the minified output; run the scoped startup/functional selection; sign through the protected environment; verify the expected identity; create an artifact or draft; check downloads and update/deployment compatibility; publish only the intended mode. Keep store upload separate if Play is the actual distribution channel.

### Investigate a failure

Preserve the original failing/interrupted evidence, source/artifact identity and cleanup state. Fix the evidenced defect or missing prerequisite. Rerun only affected/unfinished work unless a broader result was invalidated. A new source fix does not retroactively turn an old artifact or test result into a pass.

### Run maintenance

Preview the intended cleanup or update proposal. Export required evidence and review the selected objects. Perform a separately intended mutation, then reconcile actual remote state. Do not automatically expand failed cleanup into cache deletion, production Release deletion or history rewriting.

## 17. Troubleshooting

| Symptom | Investigation |
| --- | --- |
| Run workflow button absent | Confirm `workflow_dispatch`, default-branch availability, permissions and repository Actions settings. |
| Dispatch succeeds but job is skipped | Inspect boolean/default-branch/visibility/readiness guards and required dependency outcomes. |
| Boolean false acts like true | Check whether the expression receives a boolean or a nonempty string; compare/parse explicitly. |
| VS Code shows poor hints or an unexpected picker | Confirm the workflow input type and active extension host/version; use the companion guide. Do not complete a dispatch just to preview prompts. |
| Gradle fails before tasks start | Inspect wrapper/JDK/SDK/checksum/permissions/download requirements and custom launcher behavior. |
| Offline run tries to download Gradle | Wrapper distribution was not cached; dependency offline mode alone is insufficient. |
| Cache is saved but builds remain slow | Distinguish save from restore/hit, dependency state from task/configuration state, and incompatible keys from real workload. |
| CodeQL finds no compiled code | Confirm supported extraction configuration and actual compiler execution; cached task outputs may bypass it. |
| No test cases discovered | Check real source sets, tasks, runner/classes/methods and selection filters; do not report zero-case success as coverage. |
| No instrumentation APK exists | The project may not have an instrumentation suite/dependencies; a declared runner string is not a suite. |
| Upload has no matching files | Resolve actual redirected output directories and selected variant; do not paper over it with `warn` for required evidence. |
| Emulator boots but app capture fails | Inspect install/launch identity, UI route, locale/font/settings, readiness waits and failure PNG/logcat; boot alone is not an app pass. |
| Recording is missing or corrupt | Check recorder ownership/lifetime, bounded size/time and pull/cleanup outcomes; preserve capture limitations. |
| APK will not update an installed app | Compare package, signer, version and installed identity; preserve data instead of uninstalling to bypass the conflict. |
| Release inspection flags network/native differences | Compare current product requirements and resolved shipping graph; do not copy another app's manifest/ABI policy blindly. |
| Publication times out or a tag already exists | Inspect remote tag/Release/assets against the intended receipt before any new attempt; avoid overwrite/replay. |
| Cleanup reports an API failure | Preserve uncertain objects and inspect permissions/current state; failure is not confirmed absence. |
| A queued maintenance run disappears | Review pending-slot/concurrency queue policy; non-cancelling the active run does not preserve every pending request by default. |
| A scanner reports clean unexpectedly | Check fetched refs, exclusions, configuration, actual analyzed language/build scope and incomplete-response handling. |

## 18. Adapting the architecture to another project

Port behavior and ownership contracts, not just filenames. For each reference workflow, record one of: equivalent behavior, adapted behavior, partial behavior, inapplicable feature, or deferred work with a concrete dependency. A missing application-specific test does not make generic emulator/evidence infrastructure useless; an existing screenshot helper does not make that test complete.

Use an adaptation record like this:

| Field | What to record |
| --- | --- |
| Reference workflow | Number/name/source revision and useful behavior. |
| Current project contract | Actual modules, variants, app IDs, tasks, runners, outputs and toolchain. |
| Transferable parts | Triggers, job graph, artifacts, provenance, guards and helper structure. |
| Required changes | Package/signing/version/network/ABI/backend differences. |
| Not transferred | Specific missing test/coverage/store integration or incompatible contract, with reason. |
| Verification | Source checks separately from real build/test/device/API/distribution results. |

Do not copy a flavor that does not exist, a different app's crypto fixtures, hard-coded API endpoints, credentials, database setup, signing key or automatic version-reservation scheme. Preserve working shared helpers and intentional project rules. Inspect current source before relying on an old review record.

After adapting the set, enumerate every reference workflow rather than stopping after a few familiar ones. Check supporting scripts, composite actions, input descriptions, permissions, artifact lookup, failure/cleanup behavior and source/runtime claims together. A renamed workflow can hide a significant loss of behavior if only labels are compared.
