# Widen Android version support

Lowering `minSdk` extends the range of devices eligible to install the app. Work through the build, runtime, and rollout guides using the exact variants, dependencies, and devices you support. The worked examples include a move from API 26 to API 23 and apply to both Compose and Views.

| Start here | Use it for |
| --- | --- |
| [Planning and build](planning-and-build.md) | Go/no-go, dependency floors, manifest configuration, build audit, version map and severity rubric |
| [Runtime and data](runtime-and-data.md) | API cut-offs, cryptography, locale, storage, signing, UI, networking and version-gated examples |
| [Verification and rollout](verification-and-rollout.md) | API and device matrix, smoke tests, staged rollout, printable checks and project plan |

The reference tables describe typical platform and provider behavior. Check the official API level, resolved library version and device for every flagged case. The examples establish neither device support nor security equivalence until tested in the adopting project. [Android SDK manifest reference](https://developer.android.com/guide/topics/manifest/uses-sdk-element)

[Android index](../README.md)

## Detailed index

- [1. Decide first: should you lower `minSdk`?](planning-and-build.md#1-decide-first-should-you-lower-minsdk)
- [2. The process in phases](planning-and-build.md#2-the-process-in-phases)
- [3. Phase 0: inventory and discovery](planning-and-build.md#3-phase-0-inventory-and-discovery)
- [4. Phase 1: build configuration](planning-and-build.md#4-phase-1-build-configuration)
- [5. Dependencies and their own floors](planning-and-build.md#5-dependencies-and-their-own-floors)
- [Appendix C: severity rubric](planning-and-build.md#appendix-c-severity-rubric)
- [Appendix F: Android version map](planning-and-build.md#appendix-f-android-version-map)
- [6. Reference catalog: API cut-offs and fixes](runtime-and-data.md#6-reference-catalog-api-cut-offs-and-fixes)
- [7. Crypto and security on older Android](runtime-and-data.md#7-crypto-and-security-on-older-android)
- [8. Language runtime: Java, Kotlin, desugaring, Unicode](runtime-and-data.md#8-language-runtime-java-kotlin-desugaring-unicode)
- [9. Resources, themes and UI](runtime-and-data.md#9-resources-themes-and-ui)
- [10. Background work and networking](runtime-and-data.md#10-background-work-and-networking)
- [11. Storage and databases](runtime-and-data.md#11-storage-and-databases)
- [12. Signing and packaging](runtime-and-data.md#12-signing-and-packaging)
- [13. Performance and memory on old devices](runtime-and-data.md#13-performance-and-memory-on-old-devices)
- [16. Code patterns for version-gated code](runtime-and-data.md#16-code-patterns-for-version-gated-code)
- [17. Anti-patterns](runtime-and-data.md#17-anti-patterns)
- [14. Testing and CI](verification-and-rollout.md#14-testing-and-ci)
- [15. Documentation, governance and rollout](verification-and-rollout.md#15-documentation-governance-and-rollout)
- [Appendix A: pre-flight checklist](verification-and-rollout.md#appendix-a-pre-flight-checklist)
- [Appendix B: done criteria](verification-and-rollout.md#appendix-b-done-criteria)
- [Appendix D: project plan template](verification-and-rollout.md#appendix-d-project-plan-template)
- [Appendix E: commands cheat sheet](verification-and-rollout.md#appendix-e-commands-cheat-sheet)

## Ideas for supporting old Android versions

Carried over from notes exported on 30 November 2026.

- asked to remember, as general ideas for supporting old Android versions (e.g. Android 6 / API 23): one compat wrapper for API 26+ Java APIs (such as java.util.Base64 → android.util.Base64 below 26); lint NewApi as an error at the minSdk; emulator test comparing compat output with reference vectors; busy states for slow key derivation on old phones; low-memory checks before large backups/restores; a clear error for outdated root certificates (never trust-all); document late background refresh under Doze/battery saving; test on one real old device (cold start, reboot, Keystore after lock change) before dropping the "preview" label

## All files in this folder

- [Plan and build for an older Android API](planning-and-build.md)
- [Handle Android API differences at runtime](runtime-and-data.md)
- [Verify and roll out an Android API floor change](verification-and-rollout.md)
