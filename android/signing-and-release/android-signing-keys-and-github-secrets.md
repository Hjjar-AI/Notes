# Android signing keys and GitHub secrets

Prepared 15 November 2026. This guide is independent of any application or repository. Linux/Bash commands are examples for an intended setup; none were executed while writing it. Replace paths, repository names and aliases before use. Follow the project's actual signing/build contract.

## Know which key you are handling

| Item | Purpose | Handling |
| --- | --- | --- |
| Android app-signing private key | Signs an application's distributable updates | Preserve the established identity and protected backups |
| Keystore (`.p12`, `.jks`, `.keystore`) | Container holding key entries and certificates | Private file; its extension does not establish its internal format |
| Alias | Selects an entry inside a keystore | Identifier, not a password; match the configured entry exactly |
| Store/key passwords | Unlock the container or key entry | Keep in a password manager and scoped CI secrets |
| Certificate SHA-256 fingerprint | Identifies a public signing certificate | Suitable for a public expected-identity setting |
| APK SHA-256 checksum | Identifies one exact APK's bytes | Publish alongside that artifact; it is not the certificate fingerprint |
| Store upload key | Authenticates an upload where a distribution service manages final signing | Distinguish it from the key/certificate signing installed applications |
| Android Keystore runtime key | Protects application data on a device | Separate lifecycle from the APK signer; copying an APK does not transfer it |
| API token, database key, backup passphrase | Authorizes a service or encrypts application data | Separate from app signing; never reuse signing passwords for these roles |

A release build, a signing identity and a GitHub Release page are different things. A debug APK can be attached to a Release page without becoming a production build. Publishing a page does not create or change its APK's certificate.

## Decide whether a key should be created

For an already distributed application, locate the established package name, signing identity and release records first. Reuse the intended original key or an explicitly supported signing lineage. Do not generate a replacement to bypass a missing password, failed lookup or certificate mismatch.

For a genuinely new application, create a dedicated production identity. Keep different projects and production/development identities distinct. Ordinary local debug builds can use the build tool's debug identity. A permanent separate debug identity is useful when distributed debug builds must update consistently across machines; it is not required for every project.

If a store manages app signing, follow its upload-key, app-signing and supported reset/rotation procedures. A resettable upload key does not mean the app-signing identity is freely replaceable. A locally signed APK may not update the store-installed application.

## Create a new identity once

Use the JDK's `keytool`; Android Studio is optional for these commands. Choose a private directory you own, outside tracked source and public/synchronized output folders. Do not change permissions on a shared parent directory.

```bash
umask 077
signing_dir='/replace/with/private/keys/my-app'
mkdir -p "$signing_dir"

if test -e "$signing_dir/release.p12"; then
  printf '%s\n' 'Existing keystore found. Inspect it instead of generating another key.'
else
  keytool -genkeypair -v \
    -keystore "$signing_dir/release.p12" \
    -storetype PKCS12 \
    -alias app-release \
    -keyalg RSA -keysize 3072 \
    -validity 10000 \
    -dname 'CN=Application Release'
fi
```

This is an example parameter set, not a universal platform policy. Select algorithm, size and certificate validity appropriate to the supported distribution toolchain and lifetime. The certificate subject is public metadata. Enter passwords through hidden prompts, not command arguments. For a new PKCS12 setup, use the same store/key password unless the actual toolchain explicitly supports the intended alternative; preserve an existing keystore's real settings.

`umask 077` affects new files created by that shell. It does not encrypt them, repair existing permissions or override every inherited ACL. Protect your own resulting directory/file and inspect effective access:

```bash
chmod 700 "$signing_dir"
chmod 600 "$signing_dir/release.p12"
```

If an alias already exists, inspect it. Do not delete the entry or file to make generation succeed. If `keytool` is missing, locate the installed JDK before installing additional tools.

## Record the public identity

```bash
keytool -list -v \
  -keystore "$signing_dir/release.p12" \
  -alias app-release
```

Enter the password locally. Record the certificate fingerprint labeled **SHA256**, its alias and the intended application/package. Do not confuse SHA1, a keystore-file checksum and an APK checksum with that certificate fingerprint. Whether a workflow accepts colons or lowercase hex depends on its validator.

Maintain a public release record containing the package, version, source revision, signing certificate fingerprint, APK checksum and actual verification status. Keep private backup locations and password-recovery details in protected custody records instead.

## Back up the original before relying on it

Keep separately stored protected backups and a usable password-recovery arrangement. Two files on the same drive protect against some editing mistakes but not loss of that drive. Choose storage with appropriate access control and encryption; verify that the intended custodian can recover and open a backup.

Copy without overwriting a different existing identity. Compare copies privately without printing contents; use public certificate fingerprints for reports rather than publishing hashes of private keystore containers. `.gitignore` is neither encryption nor backup, and it does not remove material already committed to history.

An APK or public certificate cannot reconstruct a lost private signing key. Recovery and supported rotation depend on the distribution model; creating a new unrelated key does not preserve ordinary update compatibility.

## Configure GitHub signing deliberately

Use names matching the workflow, rather than copying another project's prefix. A conventional environment configuration might be:

| Environment setting | Example name | Kind |
| --- | --- | --- |
| Encoded keystore | `ANDROID_KEYSTORE_BASE64` | Secret |
| Entry alias | `ANDROID_KEY_ALIAS` | Secret if the consuming workflow expects one; the alias itself is not cryptographic secret material |
| Container password | `ANDROID_STORE_PASSWORD` | Secret |
| Entry password | `ANDROID_KEY_PASSWORD` | Secret |
| Expected certificate fingerprint | `ANDROID_CERT_SHA256` | Public configuration variable |

Create the intended signing environment, such as `production-signing`, and restrict it to the appropriate trusted branch/tag patterns. Reviewer gates are a team decision, not an assumed requirement. Keep build jobs free of signing secrets; expose them only to the job/step that signs verified output.

The following commands **write GitHub configuration** when intentionally executed. Authenticate the CLI to the correct account first. On GNU/Linux, this pipeline encodes the key without displaying it or creating an extra encoded file:

```bash
set -o pipefail
if test -s "$signing_dir/release.p12"; then
  base64 -w0 "$signing_dir/release.p12" |
    gh secret set ANDROID_KEYSTORE_BASE64 \
      --repo OWNER/REPOSITORY --env production-signing
fi
```

Use GitHub's secret UI or another protected input route for passwords. Other operating systems need an equivalent encoding command. Base64 is reversible encoding, not encryption. Do not run it alone in a logged terminal, put the result in a workflow file, or upload it as an artifact.

List secret/variable **names** and check environment branch rules without retrieving or printing values. Name presence does not prove that the keystore, alias, passwords and expected certificate agree. That requires an intentional signing operation and artifact verification.

## Sign, inspect and preserve update compatibility

Build with the project's supported wrapper/entry point. Use its signing helper if provided. For direct APK signing, alignment must be completed with the appropriate pinned Android tools before signing; changes afterward invalidate the signature.

An illustrative direct signing/verification sequence is:

```bash
apksigner sign \
  --ks "$signing_dir/release.p12" \
  --ks-key-alias app-release \
  --out app-release.apk app-unsigned-aligned.apk

apksigner verify --verbose --print-certs app-release.apk
sha256sum app-release.apk
```

Locate the project's intended SDK build-tools version; the commands may not be on PATH. Keep passwords off command arguments and logs. Confirm the package, intended build type, version, expected signer and artifact checksum. Keep matching shrinker mappings/metadata with the release where applicable.

Updates normally require the same package, a compatible signing identity/lineage and an acceptable increasing version code, plus the application's actual data/schema compatibility. Coordinate codes across local and hosted distribution; tags and run numbers are not automatically Android version codes. Never uninstall or clear user data merely to make a signer conflict disappear.

## Rehearse both first install and update

Select the candidate by exact bytes and keep a synthetic installed baseline for the update. Check the package ID, version code, supported signature schemes and intended certificate before touching the test device. Exercise first launch and replace the baseline through the intended delivery path. Inspect preserved local state after the update. Keep a restricted signing receipt and a separate runtime acceptance record. A recorded signer and source prove artifact identity. Update acceptance needs its own observation. For an in-place update, record the package UID and first-install time (`adb shell dumpsys package <id>`) before and after: an unchanged pair shows the app was updated rather than reinstalled. (Used in Aqaqeer and, for direct distribution, Lects.)

## Diagnose failures without replacing identity

| Symptom | Check |
| --- | --- |
| Missing signing settings | Exact names, secret versus variable, environment assignment and access |
| Password/alias error | Correct original container, alias and saved password arrangement |
| Fingerprint mismatch | Public expected identity versus the actual signed APK certificate |
| Update rejected | Package, signer/lineage, version and distribution channel |
| Secret appears configured but job cannot use it | Job's environment, event trust context and repository/organization policy |
| Editor flags an existing environment/secret | Signed-in account, repository access and refreshed editor metadata |
| Signing failed after a successful build | Reuse only the verified matching unsigned artifact if the workflow supports that retry |

Do not fix a mismatch by changing the expected fingerprint to accept an unintended key. Do not print passwords, raw encoded keys or complete environment dumps to debug. Credential compromise requires the appropriate revocation/rotation response; changing a local filename or re-encoding a file does not revoke earlier copies.

Related: [GitHub Actions](../../git/github-actions/github-actions-builds-artifacts-and-releases.md), [toolchains](../build-and-toolchains/android-toolchains-shared-sdks-and-gradle-caches.md), [encrypted backups](../../verification-and-recovery/encrypted-backups-format-and-recovery-design.md).

<a id="source-release-signing-and-apk-distribution"></a>

<a id="source-release-signing-and-apk-distribution--android---release-signing-and-apk-distribution"></a>

## Android - Release Signing and APK Distribution

[Android guides](../README.md) · [Debug signing across accounts](shared-debug-signing-across-accounts.md)

A compiled debug or validation APK is not a verified production release. Build, signing-key creation, packaging, device installation, publication and version changes need their intended authorization. This guide describes the workflow; no artifact was built or distributed during extraction.

<a id="source-release-signing-and-apk-distribution--establish-release-identity"></a>

### Establish release identity

Choose package/application ID and a stable protected signing identity before distribution. Ordinary APK updates require compatible signatures and a valid version-code progression; changing unrelated Linux accounts does not change those requirements. Release signing must fail if its required settings are absent, rather than falling back to debug signing.

Keep the private keystore outside Git, logs, ordinary app-data backups and public artifact folders. Back it up separately under a recovery policy. Do not regenerate an existing key to repair a build. Android Play App Signing and key rotation have their own supported procedures; do not equate them with arbitrary replacement of a directly distributed debug/release key. [Android app signing](https://developer.android.com/studio/publish/app-signing).

Prompt locally for passwords or supply them through the project's approved protected CI mechanism. Never paste them into chat, commit them, or put real passwords in command arguments. Environment variables are process-visible state, not encrypted secret storage; scope them narrowly and remove them afterward. Different projects implement different property/environment names; inspect the actual signing loader.

<a id="source-release-signing-and-apk-distribution--build-the-intended-release"></a>

### Build the intended release

Confirm the real server origin/trust configuration and that any validation mode is disabled. Validation-only builds may intentionally block network traffic and must not be published as connecting production builds. Preserve the pinned JDK/Gradle/SDK/plugin set, apply the [resource preflight](../build-and-toolchains/android-toolchains-shared-sdks-and-gradle-caches.md#source-toolchain-and-build-preflight), and use the existing approved version mechanism.

Compile-only tasks do not produce APKs. Export directories can contain stale builds; identify the artifact produced by this invocation and record its source revision and hash. A custom Desktop copy can differ from the normal `app/outputs/apk/release` path or be unsigned/split. Verify the actual output, not its filename alone.

<a id="source-release-signing-and-apk-distribution--verify-before-publishing"></a>

### Verify before publishing

Use installed SDK Build Tools:

```bash
/path/to/sdk/build-tools/VERSION/apksigner verify --verbose --print-certs /path/to/app-release.apk
```

Compare its public signer SHA-256 to an independently retained expected fingerprint. Do not trust an unknown APK's self-reported fingerprint as the expected identity. Check package ID, version code/name, debuggable state, required permissions, resources, minification/serialization/navigation, and target-device startup/update behavior under the approved inspection scope.

A debug install may use a different certificate from the first real release. Decide deliberately whether to use a separate development ID or perform a data-preserving transition; an uninstall normally removes local data. Do not casually recommend uninstalling a working installation.

A signature check proves neither a successful install nor the correctness of server trust, notifications, accessibility, or runtime data handling. Verify on the intended devices/OS levels and record limits.

<a id="source-release-signing-and-apk-distribution--publish-an-existing-verified-apk"></a>

### Publish an existing verified APK

A publication helper should verify signature/package/debug flags and expected certificate before copying; source projects demonstrate an atomic destination update plus release metadata. This is a design pattern, not a universal `publish_apk.py` API.

Keep private runtime, joins, keys and logs outside the public root. Publish only the intended APK and public metadata/checksums, with intentional permissions and HTTPS download URL. Set the app's advertised version code only after the real artifact exists and is verified. A higher metadata value with no corresponding valid APK produces a false update.

For direct distribution, Android's browser/source-install permission is a user decision for a trusted download. Do not globally disable platform protections. Record source revision, artifact hash, signer, version, build environment and checks performed. Retain the previous known-good artifact under the release policy.

<a id="source-release-signing-and-apk-distribution--deep-links-versus-verified-app-links"></a>

### Deep links versus verified App Links

An HTTPS intent filter or a custom URI scheme is not proof of verified automatic opening. The source project's static-IP/self-signed configuration uses an app/browser chooser and public web fallback. Its public-domain path requires the domain, publicly trusted HTTPS, correct package, expected signing fingerprint and served association file.

For Android App Links, publish the intended public association JSON at:

```text
https://YOUR_DOMAIN/.well-known/assetlinks.json
```

Use the verified release certificate fingerprint; assetlinks contains public data, not a signing key. Serve the required content type and correct host/path under the current Android requirements. Coordinate `autoVerify`/manifest changes with that host, rebuild when authorized, then verify actual domain association and navigation on the device. Generating JSON alone proves none of those outcomes. [Android website association](https://developer.android.com/training/app-links/configure-assetlinks).

<a id="source-release-signing-and-apk-distribution--version-reservations-are-project-specific"></a>

### Version reservations are project-specific

Some reviewed launchers reserve one patch/code pair per packaging invocation, share it across variants, and retain gaps after failure/cancellation. IDE/direct Gradle/Windows paths can bypass those POSIX reservations. Preserve tracked counters and synchronize across machines; disconnected counters cannot guarantee globally unique codes. Never reuse a consumed reservation merely to make the history look tidy. See [build wrapper controls](../build-and-toolchains/project-build-wrapper-controls.md).

Source trail: [extraction map](../../library/guide-sources-and-checks.md#historical-project-extraction), especially Lects release/deployment/Android notes and the two shared-signing/build guides. Historical signing/device claims are retained as source observations, not current acceptance.

<!-- Original source metadata
---
title: Android - Release Signing and APK Distribution
---
-->
