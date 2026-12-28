# Safety and scope

Use this reference when deciding what a cleanup may touch. It complements the [cleanup procedure](cleanup-procedure.md) with authorization boundaries and protected locations.

## Authorization boundaries

- Cleanup deletes only the file classes and roots the user named. Organizing, archiving, or reviewing files does not imply permission to delete them.
- A skill or role prompt can describe a plan, but it cannot grant future permission to delete, publish, or transmit data. Check authorization at execution time.
- When the user authorizes removal, delete only the specified set. Preserve permissions and unrelated files; report counts and exceptions.
- If a requested class could contain recoverable work (temporary files, backups, shortcuts to important targets), say so before deleting and confirm the class is in scope.

## Protected locations

Exclude these from broad workspace scans unless the user explicitly includes them, and scope any such operation separately:

- Repositories and their metadata (`.git` and similar).
- Virtual environments and dependency caches.
- Application metadata and configuration folders.
- Output folders, build products, and generated reports.
- Symlinks and mounts outside the requested roots.

When in doubt, narrow the root rather than widening the pattern. A preview listing that shows unexpected paths is a signal to stop and re-scope, not to proceed.

## Symlinks, mounts, and permissions

- Do not recurse through symlinks or mounts that were not part of the requested scope.
- Treat a shortcut file as a pointer. Removing the shortcut does not remove its target, and removing the target is a separate decision.
- If a directory must be made writable temporarily to remove a file, save its exact mode first and restore it after cleanup, even when a step fails.
- Never remove a non-empty directory. Prune bottom-up only after enumeration confirms the directory is empty.

## Operating-system notes

- On Windows, Office lock files and shortcuts are common; on POSIX systems, editor swap files and OS metadata files are common. The rule is the same on both: match by exact pattern, only when named.
- Case-insensitive filesystems can make suffix matching broader than expected. Confirm the match rule (exact suffix, prefix, or basename) in the preview before applying.
- Paths with spaces, non-Latin characters, or long names need quoting in shell commands. Prefer a script that takes paths as arguments over inline shell expansion for bulk deletion.

## Preview checklist

Before applying, confirm:

- Roots and exclusions are explicit.
- Candidates are selected by exact patterns, not vague folder names.
- Shortcuts and lock files are treated as separate classes.
- Counts, representative paths, and post-cleanup checks are available.
- Original directory modes are recorded if any permission change is needed.
- Reversible staging is separated from permanent deletion.
