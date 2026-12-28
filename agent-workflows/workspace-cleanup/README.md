# Workspace cleanup

A narrowly scoped, preview-first workflow for removing explicitly named temporary files, lock files, shortcuts, and empty folders.

- [Skill entrypoint](SKILL.md)
- [Cleanup procedure](references/cleanup-procedure.md)
- [Safety and scope](references/safety-and-scope.md)
- [Prune helper](scripts/prune_empty_dirs.py)
- [Cleanup reviewer role](../roles/cleanup-reviewer.md)

[Agent workflows index](../README.md)

## Usage

Run these examples from this skill folder, or replace `scripts/` with the helper's full relative path.

```sh
python3 scripts/prune_empty_dirs.py ROOT --remove-suffix .tmp --prune-empty
python3 scripts/prune_empty_dirs.py ROOT --office-locks --prune-empty --apply
```

The first command is a preview. Add `--apply` only after the user authorizes the exact deletion set. Use `--help` for all options.
