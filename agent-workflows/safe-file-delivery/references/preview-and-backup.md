# Preview and backup

Use this reference before building or applying a [safe file delivery](../SKILL.md) package. For the post-application checks, read [apply-and-verify.md](apply-and-verify.md).

## Preview the difference

- Confirm the baseline and edited folders are the intended pair.
- Compare file names, sizes, and hashes where practical. A matching size alone is not proof of identical content.
- List new files, changed files, and files present only in the baseline.
- Treat a file present only in the baseline as a possible deletion, omission, or rename. Do not infer which.
- Skip symlinks and protected metadata unless the user explicitly includes them and the tooling handles them safely.

The [package helper](../scripts/package.py) compares file bytes, writes only new or changed files to the zip, verifies the archive, and prints baseline-only paths for review. It does not create deletion instructions or modify either source folder.

## Back up first

- Choose a backup name that does not already exist. The apply command must stop if that name is taken.
- Keep the backup outside the destination folder being replaced.
- Preserve the original folder until the applied result has been verified.
- On POSIX-like systems, `cp -a` preserves the folder structure and metadata where the platform supports it. Use the equivalent backup mechanism on other systems.
- Never use a backup command that overwrites an existing backup or deletes unrelated files.

## Output location

Keep the output zip outside the baseline and edited folders unless you have explicitly inspected why it is safe to place it there. This prevents the package from accidentally becoming an input on a later run.
