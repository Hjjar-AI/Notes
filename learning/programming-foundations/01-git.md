# Guide 1: Git

[Programming foundations](README.md) · [Learning and research](../README.md)

Git is your undo button, your history book and your safety net. For someone who codes with AI it is the most important tool, because AI can change many files in seconds.

## Contents

1. The mental model
2. First-time setup
3. Starting a project
4. `.gitignore`
5. The daily loop
6. Writing good commit messages
7. Looking at history
8. Undoing things
9. Branches
10. Merge conflicts
11. Stash
12. GitHub and remotes
13. Tags and releases
14. Leaked secrets
15. The AI coding workflow
16. Common errors
17. Practice lab
18. Cheat sheet
19. Self-check

---

## 1. The mental model

**Git** is a program on your computer that saves snapshots of your project. **GitHub**, GitLab and others are websites that keep a copy of those snapshots online. Git works fine without them.

| Word | Meaning |
|---|---|
| Repository (repo) | A project folder that Git tracks |
| Commit | A saved snapshot with a message |
| Branch | A movable label on a line of commits |
| HEAD | Where you are right now |
| Remote | A copy of the repo somewhere else |

Your changes move through three places:

```text
Working folder  --git add-->  Staging area  --git commit-->  Repository
(you edit here)               (next snapshot)                (saved history)
```

The staging area lets you choose what goes into a commit. If you changed five files but only two belong together, add only those two.

A file can be:

- **Untracked**: Git sees it but has never saved it.
- **Modified**: changed since the last commit.
- **Staged**: ready for the next commit.
- **Committed**: safely saved.

Only committed work is really safe.

## 2. First-time setup

Do this once on each computer:

```bash
git --version
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
git config --global pull.rebase false
git config --list
```

The name and email are stored inside every commit. If your repo will be public, consider the private "noreply" email that GitHub offers in its email settings.

If Git opens an editor you don't know, choose a simple one:

```bash
git config --global core.editor nano
```

## 3. Starting a project

A new project:

```bash
cd myproject
git init
# create .gitignore now (next section)
git add .
git status          # read the list before committing
git commit -m "Initial commit"
```

An existing project from the internet:

```bash
git clone https://github.com/USER/REPO.git
cd REPO
```

## 4. `.gitignore`

This file lists what Git must never save: secrets, downloaded libraries and build output.

```gitignore
# Secrets
.env
.env.*
!.env.example
*.jks
*.keystore

# Python
.venv/
venv/
__pycache__/
*.pyc
.pytest_cache/
*.sqlite3
*.db

# Vue / Node
node_modules/
dist/
coverage/

# Android
.gradle/
build/
local.properties
captures/

# System and editor
.DS_Store
*.swp
```

Commit an `.env.example` that shows which variables are needed, with fake values:

```text
SECRET_KEY=change-me
DATABASE_URL=sqlite:///app.db
```

`.gitignore` only affects untracked files. If a file is already tracked, stop tracking it (it stays on your disk):

```bash
git rm --cached .env
git rm -r --cached node_modules
git commit -m "Stop tracking local files"
```

Check why a file is ignored:

```bash
git check-ignore -v path/to/file
```

## 5. The daily loop

```bash
git status              # 1. what changed?
git diff                # 2. read the changes
git add file1 file2     # 3. choose (or: git add .)
git diff --staged       # 4. final check
git commit -m "Add task deletion"
```

Useful variations:

```bash
git add -p              # choose changes piece by piece
git commit -am "Fix typo"   # add + commit, tracked files only
```

In `git diff` output, lines starting with `-` were removed and lines starting with `+` were added. Press `q` to leave the viewer.

**How often should you commit?** Every time something works. Small commits are easy to understand and easy to undo. "Login works" is a good moment. "Two weeks of everything" is not.

## 6. Writing good commit messages

Say what the change does, as a short instruction.

| Weak | Better |
|---|---|
| `update` | `Add due date field to tasks` |
| `fix` | `Fix crash when task title is empty` |
| `changes` | `Move API address into one config file` |
| `final final` | `Release 1.0.0` |

For a bigger change, add a body that explains why:

```bash
git commit -m "Switch to session login" -m "Tokens in localStorage could be read by any script on the page."
```

## 7. Looking at history

```bash
git log                                 # full history
git log --oneline --graph --all         # compact picture
git log -p app.py                       # every change to one file
git log --grep "login"                  # search messages
git log -S "ALLOWED_HOSTS"              # when was this text added or removed?
git show abc1234                        # one commit
git diff abc1234 def5678                # between two commits
git diff main..my-branch                # between two branches
git blame app.py                        # who last changed each line
```

`abc1234` is a short commit ID. Copy real ones from `git log --oneline`.

## 8. Undoing things

Read the situation column first. Commands marked **destructive** can lose work permanently.

| Situation | Command |
|---|---|
| Unstage a file (keep the edits) | `git restore --staged file` |
| Throw away edits in one file (**destructive**) | `git restore file` |
| Throw away all edits to tracked files (**destructive**) | `git restore .` |
| Fix the last commit message | `git commit --amend -m "Better message"` |
| Add a forgotten file to the last commit | `git add file` then `git commit --amend --no-edit` |
| Undo the last commit, keep changes staged | `git reset --soft HEAD~1` |
| Undo the last commit, keep changes unstaged | `git reset HEAD~1` |
| Undo a commit that is already pushed | `git revert abc1234` |
| Get one file from an older commit | `git restore --source=abc1234 path/file` |
| Look at an old version | `git switch --detach abc1234`, then `git switch -` to return |

Rules:

- `--amend` and `reset` rewrite history. Use them only on commits you have not shared.
- `revert` adds a new commit that cancels an old one. It is safe for shared history.

### The dangerous commands

```bash
git reset --hard HEAD      # destroys all uncommitted changes to tracked files
git clean -nd              # PREVIEW which untracked files would be deleted
git clean -fd              # DELETES those untracked files
git push --force           # can destroy commits on the server
```

If you must force push, use `git push --force-with-lease`. It refuses if the server has commits you have not seen.

### Rescue with reflog

Git remembers where HEAD has been, even after a bad reset:

```bash
git reflog
# find the line from before the mistake, for example abc1234
git branch rescue abc1234
git switch rescue
```

Reflog only knows about things that were committed (or stashed). Edits that were never committed cannot be recovered this way.

## 9. Branches

A branch lets you try something without touching the working version.

```bash
git switch -c redesign        # create and move to it
git branch                    # list branches
# ...work and commit...
git switch main
git merge redesign            # bring the work into main
git branch -d redesign        # delete when merged
```

If the experiment failed:

```bash
git switch main
git branch -D redesign        # delete even though it was not merged
```

A simple strategy for one person:

- `main` always works.
- One branch per feature or per experiment.
- Merge only after you tested it.

**Fast-forward or merge commit?** If `main` did not move since you branched, Git just slides the `main` label forward. If both moved, Git creates a "merge commit" that joins them. Both are normal.

## 10. Merge conflicts

A conflict happens when two branches changed the same lines. Git can't choose, so you must.

```text
<<<<<<< HEAD
title = "My Tasks"
=======
title = "Task List"
>>>>>>> redesign
```

The top part is your current branch. The bottom part is the branch you are merging.

1. Run `git status` to list conflicted files.
2. Open each one and keep the correct text. It can be one side, both or a new line.
3. Delete all three marker lines.
4. Test the app.
5. Finish:

```bash
git add path/to/file
git commit
```

Changed your mind?

```bash
git merge --abort
```

If you ask AI to solve a conflict, ask it to explain what each side was trying to do, and test afterwards.

## 11. Stash

Stash puts unfinished work aside so you have a clean folder.

```bash
git stash push -u -m "half done search screen"   # -u includes new files
git stash list
git stash pop                 # bring back the newest and remove it from the list
git stash apply stash@{1}     # bring back a specific one and keep it
git stash drop stash@{1}      # delete one
```

A stash is temporary storage. For anything important, commit on a branch.

## 12. GitHub and remotes

### Set up an SSH key (once)

```bash
ssh-keygen -t ed25519 -C "you@example.com"
cat ~/.ssh/id_ed25519.pub
```

Copy the output into GitHub under Settings, then SSH and GPG keys. Share only the `.pub` file. The other file is your private key.

```bash
ssh -T git@github.com
```

### Connect and push

Create an empty repository on GitHub, then:

```bash
git remote add origin git@github.com:USER/REPO.git
git remote -v
git push -u origin main
```

Later:

```bash
git push                 # send your commits
git fetch                # download news, change nothing of yours
git pull                 # fetch + merge
git push -u origin redesign    # publish a branch
```

Start each work session with `git pull` if you use more than one computer.

### Pull requests

A pull request is a page on GitHub that asks to merge one branch into another. Even when you work alone it is useful: you can read the whole change in one place before accepting it.

## 13. Tags and releases

A tag is a permanent name for one commit.

```bash
git tag -a v1.0.0 -m "First public version"
git push origin v1.0.0
git tag                     # list
git switch --detach v1.0.0  # look at that version
```

Version numbers are often `MAJOR.MINOR.PATCH`: breaking change, new feature, bug fix. For Android, also increase `versionCode` for every release you upload.

## 14. Leaked secrets

If a key or password was committed, especially to a public repo:

1. **Change the secret first.** Assume someone already copied it.
2. Remove it from the code and load it from an environment variable.
3. Add the file to `.gitignore` and run `git rm --cached` on it.
4. Only then think about cleaning the history (tools such as `git filter-repo`). This rewrites history, so read the instructions carefully and keep a backup.

Step 1 is the one that protects you.

## 15. The AI coding workflow

**Before** you ask for a change:

```bash
git status                   # should be clean
git switch -c ai/add-search
```

**After** the AI finishes:

```bash
git status                   # which files were touched?
git diff --stat              # how much changed?
git diff                     # read it
```

Warning signs in a diff:

- Files you did not ask about
- Deleted tests, or tests edited to pass
- New packages you don't know
- Keys or passwords written into code
- Large blocks removed "for simplicity"

**If it is good:** test, commit, merge.

**If it is bad:**

```bash
git stash push -u -m "rejected AI attempt"   # set aside, recoverable
```

You can delete that stash later with `git stash drop` once you are sure.

## 16. Common errors

| Message | What it means and what to do |
|---|---|
| `fatal: not a git repository` | You are in the wrong folder, or never ran `git init` |
| `Please tell me who you are` | Set `user.name` and `user.email` |
| `rejected ... non-fast-forward` or `fetch first` | The server has newer commits. Run `git pull`, fix conflicts, then push |
| `Your local changes would be overwritten` | Commit or stash first |
| `detached HEAD` | You are on a commit, not a branch. `git switch -` or `git switch -c new-branch` |
| `Permission denied (publickey)` | The SSH key is not added to GitHub, or SSH uses another key |
| `refusing to merge unrelated histories` | Two separate repos. Make sure you have the right remote before forcing anything |
| `.gitignore` does nothing | The file is already tracked. Use `git rm --cached` |
| `CONFLICT (content)` | See section 10 |

## 17. Practice lab

Do this in an empty folder. Nothing important can break.

```bash
mkdir git-lab && cd git-lab
git init -b main
echo "line one" > notes.txt
git add notes.txt
git commit -m "Add notes"

echo "line two" >> notes.txt
git diff
git commit -am "Add second line"

git switch -c experiment
echo "experimental line" >> notes.txt
git commit -am "Try something"

git switch main
echo "main line" >> notes.txt
git commit -am "Change main"

git merge experiment        # a conflict, on purpose
```

Now open `notes.txt`, fix it, then:

```bash
git add notes.txt
git commit -m "Merge experiment"
git log --oneline --graph
```

Next challenges:

1. Delete `notes.txt`, then get it back with `git restore notes.txt`.
2. Make a commit, undo it with `git reset --soft HEAD~1`, then commit it again.
3. Run `git reset --hard HEAD~1`, then recover with `git reflog`.
4. Commit a fake `.env`, then stop tracking it.

## 18. Cheat sheet

```text
SETUP    git init | git clone URL
LOOK     git status | git diff | git diff --staged | git log --oneline --graph --all
SAVE     git add <file> | git commit -m "msg"
BRANCH   git switch -c name | git switch name | git merge name | git branch -d name
UNDO     git restore --staged file | git restore file* | git reset --soft HEAD~1 | git revert ID
ASIDE    git stash push -u | git stash pop
REMOTE   git remote add origin URL | git push -u origin main | git pull | git fetch
TAG      git tag -a v1.0.0 -m "msg" | git push origin v1.0.0
RESCUE   git reflog | git branch rescue ID
         * destructive
```

## 19. Self-check

1. What is the difference between `git add` and `git commit`?
2. Which is safe for a pushed commit: `reset` or `revert`?
3. You committed a password. What do you do first?
4. Does `git stash` save new files by default?
5. What do the lines with `<<<<<<<` mean?

**Answers:** (1) `add` chooses what goes in the next snapshot, `commit` saves it. (2) `revert`. (3) Change the password. (4) No, use `-u`. (5) Two branches changed the same lines and you must decide.

## Go deeper

- [Repository and commit hygiene](../../git/repository-hygiene.md)
- [Branches and conflicts](../../git/branches-and-conflicts.md)
- [Daily work and recovery](../../git/daily-work-and-recovery.md)
- [History rewrites and secret cleanup](../../git/history-rewrites-and-secret-cleanup.md)
- [New project repository checklist](../../git/new-project-repository-checklist.md)
- [Git cheat sheet](../../git/git-cheat-sheet.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. Git commands in this guide were checked against the current Git manual entries for `switch`, `restore`, `reset`, `revert`, `reflog` and `push --force-with-lease`; no repository was created or rewritten here. Source-only review: nothing in it was executed end to end on the target stack.
