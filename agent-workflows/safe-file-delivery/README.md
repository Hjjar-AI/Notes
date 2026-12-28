# Safe file delivery

Package and return edited files without overwriting or losing the user's work.

- [Skill entrypoint](SKILL.md)
- [Preview and backup](references/preview-and-backup.md)
- [Apply and verify](references/apply-and-verify.md)
- [Package helper](scripts/package.py)

[Agent workflows index](../README.md)

## Usage

```sh
python3 scripts/package.py BASE_DIR NEW_DIR changes.zip
```

The helper creates and verifies an archive of new and changed files. It does not delete files, apply the archive, or decide removals and renames.
