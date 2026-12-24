# Git cheat sheet

A task-first command reference. Explanations and safety notes are in [Daily Git work and recovery](daily-work-and-recovery.md) and [Branches and conflicts](branches-and-conflicts.md). Run `git status --short --branch` before and after anything destructive.

## Inspect

| Goal | Command |
| --- | --- |
| Short status with branch | `git status --short --branch` |
| Unstaged changes | `git diff` |
| Staged changes | `git diff --staged` |
| Compact history | `git log --oneline --graph --decorate --all -20` |
| Changes on a branch since it left main | `git log main..feature` and `git diff main...feature` |
| Show one commit | `git show <commit>` |
| Who changed a line | `git blame -L 40,60 path/to/file` |
| Find commits that added or removed text | `git log -S"text" --oneline` |
| Find commits that touched a file | `git log --follow --oneline -- path/to/file` |
| Remotes | `git remote -v` |

`main..feature` lists commits reachable from `feature` but not from `main`. The three-dot diff `main...feature` compares `feature` against the common ancestor, which is what a pull request shows.

## Stage and commit

| Goal | Command |
| --- | --- |
| Stage specific files | `git add path/one path/two` |
| Stage parts of a file | `git add -p` |
| Unstage, keep edits | `git restore --staged path/to/file` |
| Discard working edits to a file (cannot be undone) | `git restore path/to/file` |
| Commit | `git commit -m "Short imperative summary"` |
| Fix the last commit message or add a forgotten file | `git commit --amend` |
| Commit without opening an editor for a trivial amend | `git commit --amend --no-edit` |

Amending rewrites a commit. Do not amend a commit that others already pulled.

## Branches

| Goal | Command |
| --- | --- |
| List local and remote branches | `git branch -a` |
| Create and switch | `git switch -c feature/name` |
| Switch | `git switch main` |
| Rename the current branch | `git branch -m new-name` |
| Delete a merged branch | `git branch -d feature/name` |
| Force-delete an unmerged branch | `git branch -D feature/name` |
| Remove stale remote-tracking refs | `git fetch --prune` |
| Track an upstream when first pushing | `git push -u origin feature/name` |

## Sync

| Goal | Command |
| --- | --- |
| Download without changing your files | `git fetch origin` |
| Update with a fast-forward only | `git pull --ff-only` |
| Update by rebasing local commits | `git pull --rebase` |
| Push the current branch | `git push` |
| Push after rewriting your own branch | `git push --force-with-lease` |

`--force-with-lease` refuses to overwrite remote work you have not fetched. Prefer it to `--force`.

## Combine work

| Goal | Command |
| --- | --- |
| Merge a branch into the current one | `git merge feature` |
| Always create a merge commit | `git merge --no-ff feature` |
| Abort a merge in progress | `git merge --abort` |
| Replay your commits on top of main | `git rebase main` |
| Abort or continue a rebase | `git rebase --abort`, `git rebase --continue` |
| Clean up the last 4 commits | `git rebase -i HEAD~4` |
| Copy one commit onto this branch | `git cherry-pick <commit>` |
| Take one file from another branch | `git restore --source=other-branch -- path/to/file` |

## Stash

| Goal | Command |
| --- | --- |
| Save tracked changes and untracked files | `git stash push -u -m "describe it"` |
| List stashes | `git stash list` |
| Reapply and keep the stash | `git stash apply stash@{0}` |
| Reapply and drop it | `git stash pop` |
| Remove a stash | `git stash drop stash@{0}` |

## Undo

| Goal | Command | Effect |
| --- | --- | --- |
| Undo a pushed commit safely | `git revert <commit>` | Adds a new commit that reverses it |
| Undo the last commit, keep changes staged | `git reset --soft HEAD~1` | History moves, files stay |
| Undo the last commit, keep changes unstaged | `git reset --mixed HEAD~1` | History and index move, files stay |
| Throw away the last commit and its changes | `git reset --hard HEAD~1` | Destroys uncommitted work too |
| Find a lost commit | `git reflog` | Lists where `HEAD` has been |
| Preview untracked files that `clean` would delete | `git clean -nd` | Dry run |
| Delete untracked files and folders | `git clean -fd` | Cannot be undone |

Before any `reset --hard` or `clean -fd`, check `git status` and consider `git stash push -u`.

## Tags and releases

| Goal | Command |
| --- | --- |
| Annotated tag | `git tag -a v1.2.0 -m "Release 1.2.0"` |
| Push a tag | `git push origin v1.2.0` |
| List tags | `git tag --list "v1.*"` |
| Delete a local tag | `git tag -d v1.2.0` |

## Find a regression

```bash
git bisect start
git bisect bad                # current commit is broken
git bisect good v1.1.0        # last known good
# Git checks out a middle commit. Test it, then answer:
git bisect good               # or: git bisect bad
git bisect reset              # when finished
```

`git bisect run ./test-script.sh` automates the loop when the script exits `0` for good and non-zero for bad.

## Useful configuration

```bash
git config --global pull.ff only
git config --global fetch.prune true
git config --global rebase.autoStash true
git config --global alias.st "status --short --branch"
git config --global alias.lg "log --oneline --graph --decorate --all"
```

Review a setting before adding it globally. See [Daily Git work and recovery](daily-work-and-recovery.md#identity-and-authentication) for identity and authentication.

[Troubleshooting playbook](git-troubleshooting-playbook.md) · [Git index](README.md)
