# Git in VS Code

[All Git guides](../git/README.md) · [Command-line workflow](../git/daily-work-and-recovery.md)

VS Code uses Git installed on your computer. Its menus vary with version, extensions, settings, and repository state. In a workspace containing several repositories, select the intended repository before staging, committing, or syncing.

## Review, stage, commit, publish

1. Open Source Control (`Ctrl+Shift+G` on Linux/Windows).
2. Open each changed file's diff. Save the file before staging its latest edits.
3. Stage the intended files or selected ranges with **+**. Review **Staged Changes**.
4. Enter a message and commit the staged content locally.
5. Push to an existing upstream or use **Publish Branch** to establish one. Confirm its destination.

**Changes** shows unstaged edits; **Staged Changes** shows the index. A file can appear in both if edited again after staging. The commit contains the staged version. Smart Commit and Commit All can stage content automatically; inspect their settings and resulting diff instead of assuming all menu actions behave like Commit Staged.

## What changes files?

| Action | Effect |
| --- | --- |
| Fetch | Downloads objects and updates fetched refs; does not integrate into working files |
| Pull | Fetches then integrates; can change files |
| Pull (Rebase) | Replays local commits; changes their IDs |
| Sync Changes | Usually pulls then pushes; can change files and publish commits |
| Push | Publishes commits; excludes uncommitted edits |
| Switch / checkout | Changes the checked-out revision and can update files |
| Discard Changes | Can permanently remove uncommitted content |

Use Fetch when you want to inspect incoming changes first. **Git: Autofetch** controls remote checks; it does not automatically merge files. **Git: Confirm Sync** and **Git: Enable Smart Commit** affect confirmations and staging behavior where available.

In the terminal, inspect the fetched branch explicitly:

```bash
git status --short --branch
git fetch origin
git log --oneline HEAD..origin/main
git diff HEAD origin/main
```

Replace `origin/main` with the branch you intend to compare. To update a clean local `main`, `git merge --ff-only origin/main` refuses a divergent merge; it still changes working files on success.

## Common actions

| Menu action | Meaning and caution |
| --- | --- |
| Unstage | Removes content from the next commit; keeps working files |
| Amend | Replaces the last commit; check all staged content and whether it was shared |
| Undo Last Commit | Moves local history; inspect resulting status and avoid uncoordinated shared rewrites |
| Commit Signed Off | Adds a trailer, not a cryptographic signature |
| Fetch (Prune) | Removes stale remote-tracking refs, not local branches |
| Merge | Integrates another branch into the selected current branch |
| Rebase | Replays selected branch commits onto another base |
| Stash Include Untracked | Shelves tracked edits and new untracked files locally |
| Apply Stash | Restores edits while retaining the entry |
| Pop Stash | Restores edits and drops the entry on success; conflicts normally retain it |
| Drop Stash | Deletes the saved entry; verify it is no longer needed |
| Push Tags | Can publish multiple tags; prefer publishing the intended tag explicitly |

## Conflicts and recovery

Read both sides in the merge editor, edit the result, save, and stage resolved paths. “Current” and “incoming” depend on the operation; rebase's sides can be surprising. Continue the active merge/rebase/cherry-pick, or use its matching abort action. See [conflicts](../git/branches-and-conflicts.md).

Before discarding content, preserve any needed edits independently. Editor local history and Git reflogs are useful recovery aids but do not guarantee recovery of uncommitted files. For detached work, create a branch before switching away. See [undo and recovery](../git/daily-work-and-recovery.md).

## References

[VS Code source control](https://code.visualstudio.com/docs/sourcecontrol/overview), [VS Code staging and commits](https://code.visualstudio.com/docs/sourcecontrol/staging-commits).


## Multiple repositories in VS Code

Choose a monorepo when shared changes benefit from atomic commits and common tooling. Separate repositories can have different access, release schedules, and deployment rules; different frameworks alone do not require separate repositories.

With separate repositories, use **File → Add Folder to Workspace**, then save the workspace. Example:

```json
{
  "folders": [
    { "name": "Frontend", "path": "frontend" },
    { "name": "Backend", "path": "backend" },
    { "name": "Android", "path": "android" }
  ]
}
```

Check the selected Source Control repository and terminal directory before every operation. The workspace does not merge histories or make cross-repository changes atomic. See the [Quiz workflow](../git/coordinating-multiple-repositories.md).
