# Apply and verify

Use this reference after previewing a [safe file delivery](../SKILL.md) package. For the baseline and backup checks, read [preview-and-backup.md](preview-and-backup.md).

## Apply only with authorization

- Inspect the archive listing and the baseline-only list before applying.
- Use a backup-then-apply sequence that stops if the backup name exists.
- Keep the original folder until the result is checked.
- Do not treat a successful zip extraction as proof that all changes were applied correctly.

## Verify the result

- Compare the destination files with the packaged new and changed files.
- Check that unrelated files remain and that no unexpected files were added.
- Inspect any reported removals or renames separately; a normal unzip does not perform them.
- Record what was checked, what remains unverified, and whether the user confirmed the apply step.

## Handoff

Report the archive path, baseline and edited folder roles, counts of new and changed files, baseline-only paths, backup location, and verification result. If the changes have not been applied, say so explicitly.

The helper is standard-library Python. From this skill folder, run `python3 scripts/package.py --help` for its exact interface, or use the helper's full relative path.
