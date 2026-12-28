---
name: workspace-cleanup
description: Safely remove explicitly identified temporary files, shortcuts, lock files, and empty folders from a workspace. Use when the user requests cleanup. Do not use to infer deletion of unrelated material.
---

# Workspace Cleanup

Clean only the file classes and directory scope the user named. Cleanup never implies permission to delete anything else.

## When to use

- The user names temporary files, Office lock files, shortcuts, or empty folders for removal.
- A workspace needs a preview-first cleanup with counts and a rescan.

## When not to use

- Organizing documents into a filing system (use [document archiving](../document-archiving/SKILL.md)).
- Removing databases, logs, media, archives, installers, or files with unknown extensions unless the user names them.
- Inferring that organizing files also authorizes deleting them.

## Procedure

1. Resolve the intended workspace roots and exclude protected application or repository metadata where appropriate. See [safety-and-scope.md](references/safety-and-scope.md).
2. Inventory exact candidate files by name and suffix. Count them by root and show a few examples before a large deletion.
3. Distinguish temporary files, Office lock files such as `~$...`, and shortcut files such as `.lnk`. A shortcut can point to an important file; delete it only when the user included shortcuts in scope.
4. Delete only matching files. Do not recurse through symlinks or mounts that were not part of the requested scope.
5. Prune empty directories bottom-up. A directory that still contains any other file or subdirectory must remain.
6. Restore any directory permissions changed temporarily for cleanup.
7. Rescan the same roots and report counts removed and remaining.

For the detailed sequence, read [cleanup-procedure.md](references/cleanup-procedure.md). For authorization boundaries and protected locations, read [safety-and-scope.md](references/safety-and-scope.md).

## Helper script

Use [prune_empty_dirs.py](scripts/prune_empty_dirs.py) for preview-first removal of explicitly selected suffixes and empty directories. It defaults to preview mode and requires `--apply` to delete. Run it with `--help` for options and examples.

For an independent read-only review of a proposed cleanup, see [cleanup-reviewer](../roles/cleanup-reviewer.md). For workspace defaults on scope and private data, see [workspace collaboration defaults](../workspace-collaboration-defaults.md).

Source: generalized from a reusable agent and skill kit supplied for integration; examples use synthetic values and no project-specific paths.
