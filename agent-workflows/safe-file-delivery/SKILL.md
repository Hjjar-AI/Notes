---
name: safe-file-delivery
description: Return edited files to the user's own folder without overwriting or losing work. Use after changes were made on a copy, in a cloud or sandbox session, or when changes must be delivered as a zip or file set.
---

# Safe File Delivery

Deliver a reviewable change set, not an unnoticed replacement of the user's folder. The workflow is folder-agnostic and works with any supported packaging tool.

## When to use

- Changes were made on a copy, in a cloud session, or in a sandbox.
- The user's original folder has changed since the copy was made.
- A zip or file set must be applied back to the user's machine.

## When not to use

- Organizing documents into a filing system (use [document archiving](../document-archiving/SKILL.md)).
- Cleaning temporary files (use [workspace cleanup](../workspace-cleanup/SKILL.md)).

## Workflow

1. **Confirm the baseline.** Before building, confirm the user's folder still matches the version you edited from by comparing names, sizes, or hashes. If the user changed files since, merge those edits first.
2. **Package only new and changed files.** Use the included helper or an equivalent tool. Run the example from this skill folder, or replace `scripts/` with the helper's full relative path:

   ```sh
   python3 scripts/package.py BASE_DIR NEW_DIR changes.zip
   ```

   The helper verifies that the archive contains the expected bytes and lists files that exist only in the baseline. It never deletes anything. Read [preview-and-backup.md](references/preview-and-backup.md) before applying a package.
3. **Inspect the change set.** Check additions, modifications, and files that exist only in the baseline. Removals and renames are decisions for the user; do not script deletion or silently omit them.
4. **Back up before applying.** Give one platform-appropriate command that backs up, then applies, and stops if the backup name is taken. On a POSIX-like system, an example shape is:

   ```sh
   cd PARENT && test ! -e FOLDER.bak && cp -a FOLDER FOLDER.bak && python3 -I -m zipfile -e changes.zip FOLDER && echo DONE
   ```

   Replace the placeholders with inspected paths. This example does not handle removals or renames; do not use it as a blanket apply command.
5. **Report the state accurately.** Say the changes have not been applied until the user confirms. Say what to check afterwards and distinguish a created archive from an applied change.
6. **Verify and hand off.** Compare the resulting files with the package, check that unrelated files remain, and report any removals or renames separately. Read [apply-and-verify.md](references/apply-and-verify.md).

## Safety boundary

Packaging does not grant permission to overwrite, delete, or transmit private content. Authorization is checked at execution time. Keep credentials, tokens, and personal records out of reusable instructions and examples.

For workspace defaults, see [workspace collaboration defaults](../workspace-collaboration-defaults.md).

Source: generalized from a reusable agent and skill kit supplied for integration; examples use synthetic values and no project-specific paths.
