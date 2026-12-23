# Git troubleshooting playbook

Find the message or symptom, confirm the cause, then apply the smallest fix. Run `git status` and `git log --oneline -5` first so you know the starting state. For commands, see the [cheat sheet](git-cheat-sheet.md).

| Symptom | Jump to |
| --- | --- |
| `HEAD detached` | [Detached HEAD](#detached-head) |
| `rejected ... non-fast-forward` or `fetch first` | [Push rejected](#push-rejected) |
| Commit landed on the wrong branch | [Commit on the wrong branch](#commit-on-the-wrong-branch) |
| Merge or rebase stopped with conflicts | [Conflicts in progress](#conflicts-in-progress) |
| Branch or commit seems gone | [Recover lost work](#recover-lost-work) |
| `Permission denied (publickey)` or `403` | [Authentication failures](#authentication-failures) |
| `src refspec main does not match any` | [No commits or wrong branch name](#no-commits-or-wrong-branch-name) |
| `refusing to merge unrelated histories` | [Unrelated histories](#unrelated-histories) |
| File larger than GitHub allows | [Large files](#large-files) |
| `Unable to create '.git/index.lock'` | [Lock file](#lock-file) |
| Every line shows as changed | [Line endings](#line-endings) |
| A password or token was committed | [Exposed credential](#exposed-credential) |

## Detached HEAD

You checked out a commit or tag rather than a branch. New commits there are easy to lose.

```bash
git switch -c rescue/my-work      # keep the commits on a new branch
# or, to leave without keeping anything:
git switch main
```

## Push rejected

The remote has commits you do not have.

```bash
git fetch origin
git log --oneline HEAD..origin/main      # what you are missing
git pull --rebase                        # or: git merge origin/main
git push
```

If you intentionally rewrote your own branch (amend, interactive rebase), use `git push --force-with-lease`. Never force-push a shared branch without agreement.

## Commit on the wrong branch

The commit exists only locally and nothing is pushed:

```bash
git branch feature/correct          # new branch at the current commit
git reset --hard HEAD~1             # move the wrong branch back one commit
git switch feature/correct
```

Run `git status` first. `reset --hard` discards uncommitted changes. If the commit was already pushed, use `git revert` on the wrong branch instead of resetting.

## Conflicts in progress

```bash
git status                       # lists "both modified" files
# edit each file, remove the <<<<<<<, =======, >>>>>>> markers, keep the right result
git add path/to/resolved-file
git merge --continue             # or: git rebase --continue
```

To stop and return to the state before you began: `git merge --abort` or `git rebase --abort`. Read both sides of each conflict. If one side belongs to a teammate, ask rather than guess. In VS Code, use the merge editor described in [Git in VS Code](../IDE/git-in-vscode.md).

## Recover lost work

`git reflog` records where `HEAD` pointed, even for commits no branch references.

```bash
git reflog
git switch -c recovered <hash-from-reflog>
```

| Lost item | Where to look |
| --- | --- |
| Deleted branch | `git reflog`, then recreate the branch at the old tip |
| Commit lost by `reset --hard` | `git reflog` |
| Dropped stash | `git fsck --no-reflogs --unreachable \| grep commit`, then inspect candidates with `git show` |
| Uncommitted edits discarded with `restore` or `clean` | Usually unrecoverable. Check editor local history. |

Reflog entries expire (by default 90 days for reachable commits and 30 for unreachable ones), and garbage collection removes unreferenced objects. Recover soon.

## Authentication failures

| Message | Check |
| --- | --- |
| `Permission denied (publickey)` | `ssh -T git@github.com` shows which account the key maps to. Check that the public key is added to your account and loaded with `ssh-add -l`. |
| `Authentication failed` or `403` over HTTPS | Passwords are not accepted by GitHub for Git operations. Use a token through a credential helper or `gh auth login`. Check token scope and organization SSO approval. |
| Pushes go to the wrong account | Inspect `git remote get-url origin` and `git config user.email`. Multiple accounts: see [Multiple Linux accounts](../Systems/Shared%20Administration/Multiple%20Linux%20Accounts.md). |

Do not paste tokens into a remote URL.

## No commits or wrong branch name

`error: src refspec main does not match any` means there is no local branch named `main` with a commit.

```bash
git branch --show-current
git log --oneline -1
git branch -M main        # rename to main if your default branch is called something else
git commit --allow-empty -m "Initial commit"   # only if the repository has no commit yet
git push -u origin main
```

## Unrelated histories

Two repositories have no common ancestor. Confirm that is intended before forcing it:

```bash
git pull origin main --allow-unrelated-histories
```

For deliberate repository merges that must keep history, follow [Repository consolidation](repository-consolidation.md).

## Large files

GitHub rejects individual files over 100 MB and warns above 50 MB. If the file is only in your latest unpushed commit, remove it and amend:

```bash
git rm --cached path/to/bigfile
git commit --amend
```

If it sits deeper in history, rewriting is required. Use [History rewrites and secret cleanup](history-rewrites-and-secret-cleanup.md). For legitimate large assets consider Git LFS, covered in [Repository administration](repository-administration.md).

## Lock file

`Unable to create '.git/index.lock': File exists` means another Git process is running or one crashed.

```bash
ps aux | grep '[g]it'      # make sure no Git command is still running
rm .git/index.lock         # only if none is running
```

An editor's background Git integration can hold the lock briefly. Wait a few seconds before deleting it.

## Line endings

If a whole file appears changed, line endings differ (CRLF versus LF). Prefer a repository `.gitattributes` over per-user settings; see [Repository hygiene](repository-hygiene.md).

```bash
git diff --stat
git ls-files --eol path/to/file
```

## Exposed credential

Treat any committed secret as compromised. Rotate or revoke it first, because removing it from history does not un-expose it. Then follow [History rewrites and secret cleanup](history-rewrites-and-secret-cleanup.md).

[Cheat sheet](git-cheat-sheet.md) · [Git index](README.md)
