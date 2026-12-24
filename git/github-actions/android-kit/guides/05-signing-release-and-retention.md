# Signing, release and retention

- [9. Signing identities and secret handling](#9-signing-identities-and-secret-handling)
- [10. Versioning and release publication](#10-versioning-and-release-publication)
- [13. Cleanup without losing required evidence](#13-cleanup-without-losing-required-evidence)

## Choose a delivery channel

| Channel | Expected package and signature | Evidence |
| --- | --- | --- |
| APK preview | Configured debug package with the runner’s verified debug certificate | Version, package, artifact hash and public signer receipt |
| Repeatable QA update | Debug or separate QA package with a stable approved certificate | Install and update evidence over the designated QA fixture |
| Direct production APK | Production package with the expected release certificate | Signer continuity, version advancement, signed artifact hash and release checks |
| Google Play AAB | Bundle signed by the approved upload key. Play signs delivered APKs with the app signing key for Play App Signing | Bundle validation, app signing and upload certificate records, Play track checks |

Android signing identity, package identity and version progression jointly govern updates. Keep a protected backup of keys and a public SHA-256 fingerprint record per channel. Use an established stored key for existing users and document key rotation/lineage, store support and recovery before switching. Keep production and debug channels appropriately isolated for the project. If QA and production need to coexist on a phone, design separate application IDs early. [Android app signing](https://developer.android.com/studio/publish/app-signing).

The kit targets universal APK delivery. AAB releases require a different producer, output selector and signing procedure. Use approved bundle tooling and a signed upload bundle. Apply equivalent identity, source, version and receipt checks. Never route an AAB into `apksigner`. Architecture-specific APK or split delivery needs an explicit manifest of expected files, package/version/signature consistency and a supported installation path. Retain the exact R8 mapping when required and verify its build association. [Android build command-line reference](https://developer.android.com/build/building-cmdline) · [apksigner](https://developer.android.com/tools/apksigner).

## Isolated signing setup

Set up the applicable GitHub environment and review its protection rules before the repository readiness variable is enabled.

| Configuration | Debug 10 | Production 11 |
| --- | --- | --- |
| Environment | `android-debug-signing` | `android-release-signing` |
| Repository readiness variable | `ANDROID_CI_DEBUG_SIGNING_READY=true` | `ANDROID_CI_RELEASE_SIGNING_READY=true` |
| Environment secrets | `ANDROID_KEYSTORE_B64`, `ANDROID_KEY_ALIAS`, `ANDROID_STORE_PASSWORD`, `ANDROID_KEY_PASSWORD` | Same names with the production values |
| Environment variable | `ANDROID_CERT_SHA256` | Expected APK signer fingerprint for that channel |

Treat Base64 as a transport encoding. The encoded keystore is secret. The public certificate fingerprint is separate from the artifact hash. Keep each value in the correct GitHub scope. The sign job checks the exact APK/download manifest, repository, commit, run and attempt. It validates packaged identity and expects the configured signer on the output. It uses a temporary private keystore and runs without Gradle setup or caches. The build job never receives signing credentials. If an existing custom signing path logs secrets or emits them in build output, correct the project first.

Run 08 to inspect a production candidate without signing. It matches the Android manifest identity, package version fields, debug flag, minimum/target API, standard ZIP alignment and APK membership. An unsigned candidate should have no verified signer. Add project-specific checks for expected permissions, disallowed SDK policies, native library alignment/page sizes, resource policy and shrinking behavior. Build and verify device compatibility separately. The template 08 inspects the packaged file and does not boot the release app. A project-specific extension can use a throwaway-signed copy in a fresh emulator, retaining the unsigned shipping candidate and distinct evidence.

## Verify packaged dependencies and notices

For a project that ships a dependency inventory, bind the resolved production runtime coordinates to the exact variant and source used to build the candidate. A requested-version catalog or advisory scan is not a packaged-license inventory. Review required license texts, notices and attribution for that resolved scope, including separately bundled/native components where applicable; metadata-only coordinates do not necessarily contribute executable code.

Compare the packaged inventory and complete intended notice assets against the reviewed source in every expected APK or split set. Record component identities, notice-file hashes, APK hashes and the build/signing receipt. Check downloaded bundle checksums before relying on the comparison. Keep the inventory readable and ship actual required texts rather than temporary verification-status prose. This is an adopting-project extension, not a license scanner or an existing promise made by templates 08 and 11; it does not establish installed-update or human acceptance.

## Optional automatic numbering

An adopting project can make a manual version override optional: a blank value selects the next eligible code, while a supplied value must satisfy the project's numeric range and exceed its known version floors. Resolve the live authority and reserve once under the project's shared serialization, including any coordinated local/distributed floor. Pass that reservation output to every build, signing and publication consumer. Do not independently recalculate it in later jobs or leave one consumer reading a possibly blank original input.

Show the previous reservation, chosen version/code, automatic or manual selection mode and exact source commit in the run summary. Downstream job labels can expose the selected version while retaining stable job IDs and any required-check contract. A previous reservation may represent a failed or unpublished build; label it separately from the latest released or installed version. A dispatch hint should explain automatic selection without embedding a current number that becomes stale.

Pushing a commit alone need not consume a code: document the actual allocation event. A queued run still builds its selected source SHA even if further commits arrive; do not silently switch source after reserving or approving it. Preserve consumed reservations on failure and reconcile uncertain outcomes before another write. This is an optional adoption pattern; templates 10 and 11 keep their existing version-source contract and do not install a registry or automatic release trigger.

## Keep candidates bound to their source

Agree the authorized gate order before consuming a release reservation. Respect the project's test-development stops and any requirement to run final lint last; these guides do not authorize extra runs or reorder those gates. A later code, resource, dependency, notice or build-input repair can invalidate an already signed candidate. Retain that candidate and its receipt as evidence of the earlier source, and identify the replacement candidate explicitly. Documentation-only changes outside packaged/build inputs need not invalidate its bytes.

Where the project's allocator consumes a code per packaging attempt, preserve that reservation even when the build fails or its candidate is superseded. Never reset, reuse or silently increment an explicitly approved code to recover. Use the next code within existing authorization, or obtain authorization if the proposed code falls outside it, and create fresh build/signing/comparison receipts. Record the superseded and replacement identities. These allocator rules are project choices; the kit does not install a central counter or force code consumption for every check.

## Rehearse an in-place update

1. Select an approved previous APK and the exact candidate intended for distribution. Verify both against their receipts. Use the same package, compatible signing lineage and a higher candidate `versionCode`. A retained earlier signed APK is a useful baseline only when its identity and fixture fit the update question.
2. Use a dedicated, authorized emulator. Install the baseline and create representative synthetic state. Record the serial, API, signer, package, version, installation identity and the state you will compare.
3. Recheck the owned device and installation, then install the candidate in place. For a single APK, bind the command to the selected serial:

   ```sh
   adb -s "$serial" install -r "$candidate_apk"
   ```

4. Cold-start, verify the installed candidate and compare the installation identity and representative persisted data. Record any failure and retain the original installation for diagnosis. Check ownership before cleanup.

Repeat through the actual distribution channel when that channel is in scope. Keep the signed-APK rehearsal separate from startup smoke and fresh-install evidence.

## Promote exact bytes

The packaged signing artifact is the endpoint of 10 and 11. A publication extension should accept only an approved signed artifact for a trusted ref. Use a separate job, explicit mode, release environment, scoped `contents: write` and no keystore. Verify run attempt, source SHA, manifest, expected certificate, package, version, mapping and asset set immediately before publishing. A build or sign retry should produce a new receipt. A prior artifact from another attempt cannot silently stand in for it.

1. Select an environment and explicit result such as artifact, draft, prerelease or production release. Make artifact the default. Keep debug previews and prereleases out of latest production selection.
2. Check for existing tags and Releases with the intended identity. Set the target to the approved commit. Give debug and production tags separate namespaces.
3. For production, enforce monotonic `versionCode` and preserve the deployed channel’s signer lineage. If a centralized version registry is required, serialize reservation and make the record append-only. Bind each reservation to an exact commit and treat a failed or uncertain reservation as a recovery case. Simple projects can use version-controlled metadata and an explicit release cut.
4. Publish the reviewed bytes, checksum manifest and intended receipts. Keep extra diagnostics private. GitHub Releases and Actions artifacts have different retention/lifecycle policies. Use the [GitHub CLI release command reference](https://cli.github.com/manual/gh_release_create) when implementing the final write.
5. On an ambiguous network response, inspect live tag and asset state before another explicit operation. Never overwrite an existing Release or silently rebuild after approval. Record release asset fingerprints, signer, exact shipped SHA and optional matching server/client revisions. Test the representative update through the real distribution channel.

## Retention and ownership

Workflow 09 lists old completed runs by last update, scoped to the current repository. GitHub’s list endpoint and access bounds can affect coverage. A preview is an observation at one moment. An active run, rerun or new artifact can change eligibility. Preserve needed APKs, reports and logs before removal. Deleting a run can remove its logs, attempts and artifacts. Release assets, caches and source/tags are separate resources. [GitHub Actions workflow runs API](https://docs.github.com/en/rest/actions/workflow-runs).

Use the [evidence-retention procedure](06-operations-and-maintenance.md#store-configuration-decisions-with-the-project) to identify needed original results and verify retained public hashes before an approved deletion. The shared kit remains preview-only.

Workflow 14 recognizes a compatible publisher’s optional marker and lightweight tag convention:

```text
tag: android-ci-debug-<run_id>-<attempt>
<!-- android-ci-debug:v1 run=<run_id> attempt=<attempt> source=<full_sha> -->
```

A compatible bot publisher must populate real values and target the exact source commit. The preview excludes ambiguous ownership and immutable or draft Releases. It retains at least the newest selected count plus recently published or updated candidates. The kit does not create these marked Releases. Existing publishers need their own explicit ownership format, compatibility policy and provenance checks.

If a project adds deletion, keep preview as the default and use a separate scoped write path with renewed approval. Recheck resource identity, current age, completion/status, attempts, source and assets just before mutation. For debug Releases and tags, verify both identities independently. Preserve production tags and everything with uncertain provenance. Reconcile an unconfirmed write with read-only queries. Keep destructive schedules out until retention policy, repository owner and operational evidence justify them.

## 9. Signing identities and secret handling

| Identity/output | Suitable purpose | Key point |
| --- | --- | --- |
| Ephemeral debug signer | Fresh emulator or short-lived preview | Usually cannot update another differently signed installation. |
| Permanent debug signer | Stable internal/debug update channel | Preserve it independently of production identity. |
| Production APK signing key | Direct installed APK distribution | Preserve update continuity and protected backup. |
| Play upload key | Authenticate uploaded bundles/artifacts to Play | Distinct role from the app signing key used for delivered APKs. |
| Throwaway release-smoke key | Install an otherwise unsigned minified copy on a fresh owned AVD | Never publish that copy as production. |

Android installation/update signing requirements and Play App Signing are described in [Sign your app](https://developer.android.com/studio/publish/app-signing). Checksums identify bytes; a signing-certificate fingerprint identifies a signer. A keystore hash, APK hash and certificate fingerprint are different values.

A practical environment contract can use these **example names**, separately scoped to debug and production environments:

| Type | Example name | Intended value |
| --- | --- | --- |
| Secret | `ANDROID_KEYSTORE_BASE64` | Encoded keystore bytes. Base64 is transport encoding, not encryption. |
| Secret | `ANDROID_KEY_ALIAS` | Intended key alias. |
| Secret | `ANDROID_STORE_PASSWORD` | Keystore password. |
| Secret | `ANDROID_KEY_PASSWORD` | Key password. |
| Variable | `ANDROID_CERT_SHA256` | Expected public certificate fingerprint. |
| Optional variable | `ANDROID_SIGNING_READY` | Maintainer declaration to avoid starting a build before setup is ready; not proof that secrets agree. |

Prepare workflow files before keys exist, but fail clearly rather than generating a substitute production signer. Missing credentials must not silently downgrade a production workflow to a different signing identity.

Use a protected signing environment and a separate job from untrusted build execution. Decode keys only into a private temporary directory, keep passwords off command lines and logs, expose secrets only to the signing step, and remove temporary files when it exits. Do not cache the signing workspace or upload it with broad diagnostic globs. A job separation is useful only when the signing job also avoids running arbitrary build code with those secrets.

GitHub masking is a defense, not permission to print credentials or transformed values. Use individual secrets and review error paths. Environment reviewers and secret availability depend on actual settings/eligibility. [GitHub secrets guidance](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets) covers storage and delivery.

For APKs, use the supported signing/alignment order, verify the signature afterward and compare the expected certificate/package/version. APK checks do not automatically validate an AAB; choose the appropriate bundle signing/verification tools and store workflow. Preserve existing installations if the signer differs; uninstalling to bypass a conflict destroys the update-continuity check and may destroy data.

An AAB is not directly installed with `adb install`. For local bundle delivery checks, use an intentionally selected [bundletool](https://developer.android.com/tools/bundletool) process to generate/install the applicable APK set, or use the store's test track. Keep generated device APKs and their signer/provenance clear.

## 10. Versioning and release publication

Write the version policy before automating shipping. Decide where `versionCode` and `versionName` come from, which operation may increment/reserve them, how concurrent requests are serialized and how a failed/cancelled build affects reservations.

Two common designs are an explicitly supplied version or a serialized reservation system. A bare `run_number` is not automatically a global version authority across different workflows/repositories. Tag existence checks alone are not an atomic multi-writer reservation. Avoid resetting counters or reusing an already consumed reservation after an ambiguous failure.

Verification should preserve versions when that is the project's policy. There is no universal Gradle flag called `autoVersion=false`; any such property is a project-specific contract. Do not paste another application's property and assume it disables your wrapper's custom behavior.

| Publication choice | Expected effect |
| --- | --- |
| `artifact` | Upload a CI artifact; no GitHub Release entry. |
| `draft` | Create an unpublished Release for review. |
| `prerelease` | Publish a Release marked as prerelease. |
| `release` | Publish a regular Release; make latest behavior explicit. |

Keep debug distributions from accidentally replacing the production latest Release. Use a predictable tag namespace and preserve existing Releases/tags instead of applying `--clobber`, force-pushing tags or silently changing assets. See [GitHub CLI release creation](https://cli.github.com/manual/gh_release_create) for supported publication options.

Record the intended commit, build artifact checksum and signer before publication. If the write response is lost, inspect the current remote state and reconcile it with the receipt before retrying. Do not interpret a failed follow-up read as evidence that publication did not happen. A multi-step release operation can partially succeed; report that boundary rather than promising transactional rollback.

For a backend-connected app, include matching API/schema/client rollout requirements in the release process. CI should not invent endpoints, credentials or database setup as a shortcut to a green release.

## 13. Cleanup without losing required evidence

Keep distinct policies for workflow runs, ordinary CI artifacts, caches, temporary debug Releases and production Releases. A short artifact retention period does not remove the need for log/run housekeeping, and run deletion is not a substitute for debug distribution retention.

| Resource | Suggested default | Preserve explicitly |
| --- | --- | --- |
| Completed workflow runs | Preview, age threshold, recheck completion/attempt/update identity | Active/current runs and evidence needed for an open investigation. |
| Routine clips/log artifacts | Short retention selected at upload | Unique failing/interrupted evidence and required provenance. |
| Dependency/build caches | Bounded reuse/eviction policy | Active/local state and private data; do not delete indiscriminately. |
| Debug Releases/tags | Preview, owner marker, age, minimum recent count | Drafts, production/foreign entries, changed/immutable objects. |
| Production Releases | Separate owner decision | Do not put them in generic CI housekeeping. |

Deletion should be a single intended mutation followed by read-only confirmation. A 404 from an authoritative read may establish absence; an auth, timeout or transport error does not. If deletion succeeds but tag cleanup fails, report the partial result and preserve the remaining object's identity for reconciliation.

Pagination, remote races and re-runs matter. Do not claim that a GET followed by DELETE is atomic. Keep selection snapshotting and fresh identity checks, serialize related automation where possible, and operate when externally modified candidates are quiescent.

A schedule has no human preview at execution time. Give it explicit independent defaults, retain a minimum history, and enable it only after representative manual previews. Define UTC scheduling and its local-time explanation; do not assume a local timezone applies automatically. Review current [workflow-run deletion API](https://docs.github.com/en/rest/actions/workflow-runs#delete-a-workflow-run) and [Release API](https://docs.github.com/en/rest/releases/releases) semantics when implementing either cleanup.
