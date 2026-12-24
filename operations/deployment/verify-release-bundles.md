# Verify the actual release bundle

Choose the source revisions, workflow definition and intended target OS before building. In a cross-repository build, record the checked-out revisions independently. When the build calls a reusable workflow, record that workflow's definition pin too. Updating an input commit does not change the implementing workflow. [GitHub reusable workflow reference](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows)

## Build, verify and attach in order

1. Build for each supported OS and architecture. Record the archive name, digest, source revisions, OS and run/attempt that produced it.
2. Download the archive selected by that receipt. Verify the archive hash and source identities before unpacking. Inspect a clean extraction with the intended packaging prerequisites and a path containing spaces.
3. Run the extracted artifact in an isolated target environment. Check startup, local state ownership, shutdown and at least one representative user operation. Exercise only the intended feature set with synthetic inputs.
4. Publish or attach the verified bytes when authorized. Select an existing tag or reviewed commit through the project's release rules. A draft can provide a separate review gate. Preserve the artifact digest and receipts for the exact bytes approved.

When replacing a failed build, keep the earlier result and bind the retry to one exact source/definition pair. A later green smoke check applies to the archive it exercised. Project-specific package names, tags and expected runtime dependencies stay in their own build guide.

Clinic documents verifying downloaded packages separately on Linux and Windows, with an exact frontend revision recorded next to the backend commit. ShiftReport's web and native Windows packages each have their own resource and shutdown checks. These are source examples of the procedure. Clinic release automation · ShiftReport Flask bundle · [Windows packaging](windows-packaging.md)

## Smoke checks and draft releases

- Give the program a `check` command that exercises locks, MIME types, time zones, fonts and a sample PDF without reading real configuration or opening a database.
- Verify each archive on its own operating system: check the SHA-256 and source commits, extract into a path containing spaces and run the extracted program. Start it with disposable settings and confirm that anonymous access to private data is refused.
- Do not install on the verification machine anything the bundle claims to include.
- Create a draft release only from a successful run: download and verify the archives again, require the tag to point at that run's commit, and never overwrite existing assets.

*From project documents supplied on 23 December 2026; not re-tested here.*
