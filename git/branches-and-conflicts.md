# Branches, history comparisons, and conflicts

## Compare before integrating

Choose the base your project actually uses. The examples use the local remote-tracking ref `origin/main`. Use a fresh fetch when current remote state matters.

```sh
git status --short --branch
git rev-list --left-right --count origin/main...HEAD
git log --graph --oneline --left-right origin/main...HEAD
git diff --stat origin/main...HEAD
```

| Question | Command |
| --- | --- |
| Which commits are exclusive to either side? | `git log --left-right --oneline origin/main...HEAD` |
| What has my branch changed since the common ancestor? | `git diff origin/main...HEAD` |
| How do the two committed snapshots differ? | `git diff origin/main HEAD` |
| Do some commits carry equivalent patches under different IDs? | `git log --left-right --cherry-mark --oneline origin/main...HEAD` |

For a broader view of the 20 most recent commits across refs, use `git log --graph --oneline --decorate --all -20`. These comparisons use commits. Use `git diff` and `git diff --cached` to review uncommitted edits independently.

## Choose an integration method

| Situation | Operation |
| --- | --- |
| Update a local copy of the base without creating a merge commit | On the local base branch, run `git merge --ff-only origin/main`. If it refuses, inspect the divergence first. |
| Bring current base changes into a shared topic branch | On the topic branch, run `git merge origin/main` if your project uses merges. A merge preserves existing commit IDs and may create a merge commit. |
| Replay a private linear topic branch on the current base | Keep a backup branch, then run `git rebase origin/main`. Rebasing can change commit IDs. Coordinate a rewrite before rebasing a branch collaborators already use. |
| Bring over one reviewed commit | Run `git cherry-pick <commit>` on the destination branch. Verify any required earlier changes are already present. |

Before starting, inspect staged, unstaged and untracked work. Commit or save unrelated changes through your normal workflow so the integration can be reviewed and aborted cleanly. For parallel work, use a [linked worktree](daily-work-and-recovery.md#work-in-parallel-with-a-linked-worktree).

## Create, switch, and track

```bash
git switch -c feat/login origin/main
git push -u origin HEAD
git branch -vv
```

Branch prefixes such as `feat/`, `fix/`, and `docs/` help describe purpose. Matching branch names in separate repositories do not connect their histories.

## Merge the base into a feature branch

```bash
git switch feat/login
git fetch origin
git merge origin/main
```

This preserves existing commit IDs. A merge may fast-forward or create a merge commit. To update local `main` without an automatic divergence merge:

```bash
git switch main
git merge --ff-only origin/main
```

## Rebase unpublished feature commits

```bash
git switch feat/login
git fetch origin
git rebase origin/main
```

Resolve each conflict, stage the resolved paths, then run `git rebase --continue`. `git rebase --abort` abandons the operation. `--skip` drops the current patch; use it only after confirming that patch is unnecessary.

An ordinary push is enough if the branch has never been published. Rebasing a published branch requires coordination and a guarded update; see [history rewrites](history-rewrites-and-secret-cleanup.md).

## Bring a reviewed commit onto another branch

Inspect the patch and prerequisites before applying it.

```bash
git show COMMIT
git switch target-branch
git cherry-pick COMMIT
```

Resolve an interrupted cherry-pick using the [conflict procedure](#resolve-a-conflict). The resulting commit usually has a new ID.

## Resolve a conflict

First identify the active operation and the paths Git still considers unmerged. Use `git diff --name-only --diff-filter=U` for a compact path list.

```sh
git status
git diff --name-status --diff-filter=U
git ls-files -u -- path/to/file
```

Inspect the versions stored in the index as needed. Stage 1 is the common ancestor when available. In a merge, stage 2 is the checked-out side and stage 3 is the incoming side. During a rebase, stage 2 is the series rebased so far and stage 3 is the commit being replayed. Add/delete conflicts can lack one of the stages.

```sh
git show :1:path/to/file
git show :2:path/to/file
git show :3:path/to/file
```

Resolve based on the intended behavior, including changes made independently on both sides. Stage an edited path with `git add -- path/to/file`, or use `git rm -- path/to/file` if deletion is the agreed resolution. Check each path and review the full staged result.

```sh
git diff --cached --check
git diff --cached -- path/to/file
git status
```

| Active operation | Continue after resolving | Abandon the operation |
| --- | --- | --- |
| Merge | `git merge --continue` | `git merge --abort` |
| Rebase | `git rebase --continue` | `git rebase --abort` |
| Cherry-pick | `git cherry-pick --continue` | `git cherry-pick --abort` |

A rebase can stop again on the next commit. Use `git rebase --skip` only after verifying that dropping the current patch is intended. In a merge, “ours” is the checked-out side. During rebase, “ours” is the new base plus commits already replayed, and “theirs” is the commit being replayed. In VS Code, inspect the content on both sides before accepting a resolution. Review the source changes and run the project's applicable checks after completing the integration.

## Verify a rebased patch series

Record the old base and save the old tip before rewriting a private branch.

```sh
old_base=$(git merge-base origin/main HEAD)
git branch backup/topic-before-rebase HEAD
git rebase origin/main
```

Keep the same shell variable through review. Once the rebase completes, compare the old and new series.

```sh
git range-diff "$old_base"..backup/topic-before-rebase origin/main..HEAD
git diff --stat origin/main...HEAD
git status --short --branch
```

A range diff compares patches, so inspect any unexpected differences and the final snapshot. The backup branch keeps the old commits available if you need to recover them. [Recover a branch tip](daily-work-and-recovery.md#recover-intentionally) · [Git and GitHub index](README.md)

## Pull request merge choices

| Choice | Result |
| --- | --- |
| Merge commit | Preserves branch commits and records a merge |
| Squash merge | Creates one new base-branch commit containing the PR's net change |
| Rebase merge | Replays PR commits onto the base; commit IDs change |

After a squash merge, `git branch -d` may refuse deletion because the original feature commits are not ancestors of `main`. Confirm the PR was merged and its content is present before deliberately deleting that local branch. Do not repeatedly merge an old squash-merged feature branch; start a new branch from the updated base.

## Branch cleanup and forks

```bash
git fetch --prune origin
git branch -d feat/login
```

Pruning removes stale remote-tracking references, not your local branches. Delete remote branches only when the team no longer needs them. Use `git branch -m new-name` for a local rename; coordinating its remote replacement and open PRs is separate.

For a fork, `origin` usually names your fork and `upstream` the original project:

```bash
git remote add upstream https://github.com/OWNER/REPO.git
git fetch upstream
git switch main
git merge --ff-only upstream/main
```

If your fork's `main` has unique commits, inspect them before choosing an integration strategy. Push feature branches to your fork and open PRs against the original project.

## References

[git-merge](https://git-scm.com/docs/git-merge), [git-rebase and conflict sides](https://git-scm.com/docs/git-rebase), [GitHub merge methods](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges).
