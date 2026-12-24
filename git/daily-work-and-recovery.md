# Daily Git work and recovery

- [Set up Git and authenticate](#identity-and-authentication)
- [Identify the checkout and stage a change](#identify-the-checkout-before-editing)
- [Fetch, pull and push](#fetch-pull-push-and-sync)
- [Use a linked worktree](#work-in-parallel-with-a-linked-worktree)
- [Recover, undo or bisect](#recover-intentionally)

## The working model

| Area | Meaning | Inspect |
| --- | --- | --- |
| Working tree | Files currently on disk | `git diff` |
| Index / staging area | Exact content selected for the next commit | `git diff --staged` |
| Local history | Commits and references on this computer | `git log --oneline -10` |
| Remote | A separate repository used to share commits | `git remote -v` |

`HEAD` usually names the current branch's tip. `origin/main` records your last fetched view of a remote branch; it can be stale. A commit saves staged content locally. A push sends commits, including their ancestors; it does not send uncommitted files.

## Identity and authentication

```bash
git --version
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
```

Commit identity is separate from authentication. Use GitHub's private commit email if you want to avoid publishing your personal address. `--global` affects this user's repositories; use `--local` inside a repository for an override.

For HTTPS with GitHub CLI:

```bash
gh auth login
gh auth setup-git
gh auth status
```

For SSH, create a passphrase-protected key with `ssh-keygen -t ed25519`, add only its **public** key to GitHub, then use an SSH remote such as `git@github.com:OWNER/REPO.git`. Check existing keys before choosing a filename. Never put a token in a remote URL or share a private key.

## Inspect configuration and account selection

```bash
git config --list --show-origin
git config --show-origin --get-all credential.helper
git remote get-url origin
```

Configuration output can contain private paths or credential-bearing settings; review it locally before sharing it. Avoid plaintext credential storage. For a wrong-account/403 failure, check the selected account, repository permissions, token scope/approval, and organization SSO, as applicable. SSH and HTTPS use different authentication mechanisms.

For SSH diagnostics, `ssh -T git@github.com` reports which account recognizes the selected key; GitHub does not provide shell access. Add an existing key to a running agent with `ssh-add` if needed. Never overwrite an existing key just to troubleshoot authentication.

Optional repository-local settings:

```bash
git config --local core.editor "code --wait"
git config --local push.default simple
git config --local fetch.prune true
```

These are choices, not prerequisites. `fetch.prune` removes stale tracking refs on fetch. Do not copy a whole global configuration over existing identity, signing, credentials, or line-ending settings.

## Clone an existing repository

```bash
git clone https://github.com/OWNER/REPO.git
cd REPO
git status --short --branch
git remote -v
```

A shallow clone (`--depth 1`) downloads limited history; it can restrict ancestry and recovery work. For submodules, use `--recurse-submodules` when needed.

A shallow clone can be expanded with `git fetch --unshallow` when the server has the missing history. Inspect the server and clone state before depending on full ancestry.

## Start a new repository

Create the project directory and `.gitignore` first. See [ignore rules](repository-hygiene.md) before staging secrets or generated files.

```bash
git init -b main
git status --short
git add -- README.md .gitignore
# Add the intended source paths explicitly as well.
git diff --staged
git commit -m "Initial commit"
```

Create an empty repository on GitHub. If local history already exists, leave GitHub's README/license/ignore initialization unchecked. Then connect it:

```bash
git remote add origin https://github.com/OWNER/REPO.git
git remote -v
git push -u origin main
```

If `origin` already exists, inspect it before using `git remote set-url origin URL`. Do not initialize another repository inside a clone accidentally.

## Identify the checkout before editing

Run these commands from the repository you intend to change. Record the full starting commit and check for staged, unstaged, and untracked work. In an editor, run them from its integrated terminal to verify which checkout it opened.

```sh
git rev-parse --show-toplevel
git rev-parse HEAD
git status --short --branch
git worktree list
```

If the branch has an upstream, use the cached comparison below. The left count belongs to `HEAD` and the right count belongs to the upstream. Run an authorized `git fetch <remote>` first if the decision depends on current remote state. Fetch contacts the remote and updates local refs. When the branch lacks an upstream, identify the intended base explicitly.

```sh
git rev-list --left-right --count 'HEAD...@{upstream}'
```

## Review and stage a focused change

```sh
git diff --stat
git diff --cached --stat
git diff -- path/to/file
git diff --cached -- path/to/file
git add -p -- path/to/file
git diff --cached --check
git diff --cached --stat
```

`git diff` shows unstaged changes to tracked files. `git diff --cached` shows what the next commit would include. Inspect untracked files separately before staging them by path. Review renamed files, generated output, and the full staged patch before committing. Keep formatting or mass renames in their own commit when that makes a behavioral change easier to review.

For a branch review, use `git diff <base>...HEAD` to compare the committed branch with its merge base. Review local staged and unstaged changes separately. If another contributor commits while you work, re-read `HEAD` and compare the starting commit with the current one. A shrinking working-tree diff can mean some edits landed in a commit. Inspect the current file before trying to recreate a change.

For divergence, merge, rebase and conflict resolution, follow the [branch integration guide](branches-and-conflicts.md).

## Daily workflow

Start from a clean working tree; commit or safely save existing edits before switching branches.

```bash
git status --short --branch
git switch main
git fetch origin
git merge --ff-only origin/main
git switch -c feat/short-description
# Edit and save files.
git diff
git add -- path/to/changed-file
git diff --staged
git commit -m "Describe the change"
git push -u origin HEAD
```

Use `git add -p` to stage selected hunks of tracked files. Staging saves the file's content **at that moment**; later edits need staging again. `git commit -a` includes tracked modifications and deletions, but not new files.

Review the staged diff for accidental credentials, unrelated changes, generated files, and missing parts. Prefer one coherent purpose per commit. Optional prefixes such as `feat:`, `fix:`, and `docs:` should follow the repository's convention.

## Fetch, pull, push, and sync

| Action | Effect |
| --- | --- |
| `git fetch origin` | Downloads objects and updates fetched references; does not integrate into working files |
| `git pull --ff-only` | Fetches, then updates the current branch only if it can fast-forward to its upstream |
| `git pull --rebase` | Fetches, then replays local commits; replacement commits get new IDs |
| `git push` | Publishes commits according to the configured destination |
| Editor Sync | Usually pulls then pushes; inspect the editor's settings and target branch |

After fetching, inspect before integration:

```bash
git log --oneline HEAD..origin/main
git diff HEAD origin/main
git branch -vv
```

If a fast-forward fails, inspect the graph and choose a [merge or rebase](branches-and-conflicts.md). Do not force-push to solve a routine rejection. Avoid imposing a global pull strategy without considering other repositories.

## Work in parallel with a linked worktree

A linked worktree gives a task its own files, index, and checked-out commit while sharing the repository's objects and branch refs. Use a separate branch for each task and put the directory beside the main checkout. Verify that the destination and branch are available.

```sh
git worktree add -b review/workflow-docs ../repo-workflow-docs HEAD
git -C ../repo-workflow-docs status --short --branch
```

To branch from a fetched remote-tracking ref, use `git worktree add -b fix/urgent ../project-hotfix origin/main`. A branch normally has one active checkout across the worktrees. The linked folder's `.git` can be a pointer file to shared metadata.

Ignored files and machine-local configuration in the original checkout do not automatically appear in the new directory. Reuse approved shared tooling and keep credentials, caches, and release counters within the project's ownership rules. Before removing the worktree, check for staged, unstaged, untracked, and valuable ignored files. Review the branch for unpublished commits too. Use `git worktree remove <path>` without force after retaining the work you need. Removing the worktree and deleting its branch are separate decisions.

## Recover intentionally

| Situation | First action |
| --- | --- |
| Staged a file by accident | Use `git restore --staged -- path/to/file` to take it out of the next commit and keep the working copy. |
| Need to undo a published change | Review the current branch and use a revert commit through the normal review path. For a merge commit, identify the intended mainline before attempting the revert. |
| Lost the branch tip after a reset or rebase | Inspect `git reflog --date=iso`, verify the candidate with `git show --stat <sha>`, then preserve it with `git branch rescue/<name> <sha>`. Inspect the rescue branch before changing an existing branch. Reflogs are local and expire. |
| Suspect a sensitive file is already tracked | Use `git ls-files -- path/to/file` to check the index. Ignore rules cover untracked files. Rotate or revoke an exposed credential promptly. Coordinate any history repair with repository owners and follow up on logs, artifacts, and other copies. |

Use `git check-ignore -v --no-index -- path/to/file` to identify an applicable ignore rule even for a tracked path. Use `git check-attr text eol -- path/to/file` when an edit appears to change whole files. Diagnose ignore rules and line endings before staging a broad change.

See [repository hygiene](repository-hygiene.md) for the full ignore, EOL, hook and cleanup procedures.

## See the pattern in Aqaqeer

Aqaqeer keeps generated APKs, signing material, and machine-local evidence outside normal source commits through its ignore rules. Its attributes use LF for detected text, CRLF for Windows batch files, and binary handling for selected archives and assets. Use the same approach with patterns suited to the adopting project. [Aqaqeer ignore rules](../../IT%20Projects/Aqaqeer/.gitignore) · [Aqaqeer Git attributes](../../IT%20Projects/Aqaqeer/.gitattributes)

## Choose the smallest operation

| Goal | Command | Effect |
| --- | --- | --- |
| Unstage a file after an initial commit exists | `git restore --staged -- FILE` | Keeps working edits |
| Unstage a new file before the first commit | `git rm --cached -- FILE` | Keeps the new file on disk |
| Discard unstaged edits | `git restore -- FILE` | Replaces working content from the index; discarded edits can be lost |
| Recover an old file | `git restore --source=COMMIT -- FILE` | Replaces the working copy; review and commit normally |
| Undo a shared commit | `git revert COMMIT` | Creates a new inverse commit; may conflict |
| Undo the last local commit, keep content staged | `git reset --soft HEAD~1` | Moves the branch back; requires a parent commit |
| Undo the last local commit, keep content unstaged | `git reset --mixed HEAD~1` | Moves the branch and resets the index; requires a parent commit |

`git reset --hard` also resets working files and may overwrite obstructing untracked paths. It is unnecessary for routine unstaging. Reverting a merge needs a deliberate mainline-parent choice; inspect parents and read `git help revert` first.

For lost work, use `git log --graph --oneline --decorate --all` to inspect nearby refs. On a detached HEAD, save a current commit before switching away with `git switch -c rescue/detached-work`. Compare a candidate using `git show COMMIT`; see [recover intentionally](#recover-intentionally) for a lost branch tip. For an inspected single commit, see [cherry-pick](branches-and-conflicts.md#bring-a-reviewed-commit-onto-another-branch).

## Save interrupted work with a stash

```bash
git stash push -u -m "before switching tasks"
git stash list
git stash show -p 'stash@{0}'
git stash apply 'stash@{0}'
```

The default stash covers tracked edits; `-u` adds untracked files, while `-a` also includes ignored files. Ignored files can include credentials and large dependencies; use a private backup when appropriate. A stash is local Git data, not an independent backup. `apply` retains the entry. `pop` drops it after successful application; a conflict normally retains it. Inspect all restored files, including untracked ones, before dropping the specific stash.

If applying a stash onto the current base is difficult, `git stash branch rescue/stashed-work 'stash@{0}'` creates a branch from the stash's original base and applies it there. Unlike `stash apply`, it drops the named stash after successful application. Preserve the stash or an independent copy first if you need to retain it.

## Correct an unpublished last commit

```bash
git add -- path/to/correction
git diff --staged
git commit --amend --no-edit
```

For a message-only change, use `git commit --amend` with no newly staged content. Amending creates a new commit ID. If already shared, prefer a follow-up commit or coordinate a rewrite.

## Find the origin of a change

```bash
git log --follow -- path/to/file
git blame -- path/to/file
```

`--follow` traces one file across detected renames. Blame identifies commits associated with lines; it does not establish who caused a bug. Inspect the commit and surrounding history before drawing conclusions.

## Locate a regression

With a clean working tree and a reproducible way to judge each revision:

```bash
git bisect start
git bisect bad HEAD
git bisect good KNOWN_GOOD_COMMIT
# Inspect each selected revision, then choose good, bad, or skip.
git bisect good
# Repeat as appropriate; finish with:
git bisect reset
```

Run only checks authorized for that repository. Skip an unassessable revision rather than guessing. Bisect checks out historical files; do not run unfamiliar historical code automatically.

## Review the final source state

Run `git diff --check`, `git diff --staged --check`, `git status --short --branch`, and `git show --stat HEAD` as applicable. Whitespace checks can catch introduced conflict markers. Verify behavior and screen for secrets separately. [GitHub collaboration](github-repository-and-ci.md#pull-requests)

## Quick problem lookup

| Symptom | Next step |
| --- | --- |
| `not a git repository` | Check `pwd` and the intended clone location before considering `git init` |
| `src refspec main does not match any` | Check `git branch --show-current` and `git log -1`; the branch may be named differently or have no commit |
| `Permission denied (publickey)` | Confirm SSH remote, selected key, and account access; HTTPS authentication is a separate option |
| Non-fast-forward rejection | Fetch and inspect divergence; see the branches guide |
| Local edits would be overwritten | Save edits with a commit, stash, or independent backup; see recovery |
| File remains tracked after ignoring | See repository hygiene; ignore rules do not untrack files |

## References

[git-restore](https://git-scm.com/docs/git-restore), [git-reset](https://git-scm.com/docs/git-reset), [git-reflog](https://git-scm.com/docs/git-reflog), [git-stash](https://git-scm.com/docs/git-stash).

[Git everyday commands](https://git-scm.com/docs/giteveryday), [git-pull](https://git-scm.com/docs/git-pull), [GitHub authentication](https://docs.github.com/en/authentication).

[Git and GitHub guide index](README.md)
