# Git repository administration

[Git index](README.md) · [Linked worktrees](daily-work-and-recovery.md#work-in-parallel-with-a-linked-worktree) · [GitHub controls](github-repository-and-ci.md)

## Objects, references, and ranges

A blob stores file content. A tree records a directory snapshot. A commit points to a tree and its parents, with identity, timestamp, and message metadata. Branches and tags are references; a commit is immutable. Changing a commit's contents, parents, or metadata creates a different object ID.

```bash
git log --graph --decorate --oneline --all
git show-ref --heads --tags
git cat-file -p HEAD
git merge-base main origin/main
git rev-list --left-right --count main...origin/main
```

| Expression | Meaning |
| --- | --- |
| `git log A..B` | Commits reachable from B but not A |
| `git log A...B` | Commits unique to either side |
| `git diff A B` | Difference between endpoint trees |
| `git diff A...B` | Difference from the merge base of A and B to B |
| `git range-diff OLD_BASE..OLD_TIP NEW_BASE..NEW_TIP` | Comparison of two patch series |

Record old base and tip IDs before rewriting if you want a useful `range-diff`. A three-dot diff is directional; swapping endpoints changes the comparison.

## Interactive rebase

For unpublished commits with enough ancestors:

```bash
git branch backup/before-rebase
git rebase -i HEAD~3
```

`pick` retains a commit, `reword` changes its message, `edit` pauses for changes, `squash` combines it with the previous commit, `fixup` combines it while discarding its message, and `drop` removes it. Ordering changes can alter behavior or create conflicts. Inspect the resulting diff and history. For a root-inclusive operation, read `git rebase --root` rather than assuming `HEAD~3` exists.

### Fixup commits and autosquash

To fold a correction into an unpublished target commit:

```bash
git add -- path/to/correction
git diff --staged
git commit --fixup TARGET_COMMIT
git rebase -i --autosquash BASE_COMMIT
```

Choose a base before the target so it appears in the todo list. Inspect that list before continuing. This rewrites affected commit IDs; shared branches still need coordination.

## Small configuration aliases

Add only aliases you understand, using the intended scope:

```bash
git config --local alias.st "status --short --branch"
git config --local alias.lg "log --oneline --graph --all --decorate"
git config --local merge.conflictstyle zdiff3
```

`zdiff3` includes base content in conflict presentation on supported Git versions; older versions may need `diff3`. Aliases should not hide discard operations or force pushes. `git config --show-origin --get KEY` helps locate the effective setting.

## Submodules and LFS

Submodules record a particular commit of another repository:

```bash
git submodule add https://github.com/OWNER/LIB.git libs/lib
git submodule update --init --recursive
```

To update a submodule deliberately, fetch and check out the desired commit inside it, then stage and commit the changed submodule pointer in the parent repository. Ensure that commit is available to collaborators. `update --init --recursive` checks out recorded commits; it does not automatically choose the newest upstream version.

Git LFS stores pointer files in Git and large content separately:

```bash
git lfs install
git lfs track "*.psd"
git add -- .gitattributes
# Add the intended large files, review, then commit.
```

LFS must be installed and supported by the host. Tracking patterns does not retroactively convert existing history. Quotas and storage rules depend on the host; check them before uploading large datasets.

## Hooks, signing, and notes

Hooks run at specific Git events, such as `pre-commit` and `pre-push`. Local `.git/hooks` files are not committed or automatically installed by cloning. Share reviewed hook scripts or a hook manager's configuration and document installation. Local hooks can be bypassed; required server checks enforce shared policy.

Signed commits bind a commit to a signing key. GitHub can mark a signature verified when the relevant key/identity requirements are met. SSH signing configuration, after setting up and registering the appropriate public key:

```bash
git config --local gpg.format ssh
git config --local user.signingkey ~/.ssh/id_ed25519.pub
git config --local commit.gpgsign true
```

Signing and authentication are separate uses of keys; follow your key policy. Local signature verification may need an allowed-signers configuration. A `Signed-off-by` trailer is a contribution attestation, not a cryptographic signature.

`git notes add -m "Review context" COMMIT` attaches metadata without changing the commit. Notes live under separate refs and need explicit fetch/push configuration if you share them; normal commit pushes do not guarantee their transfer.

## References

[Git revisions](https://git-scm.com/docs/gitrevisions), [git-diff](https://git-scm.com/docs/git-diff), [git-worktree](https://git-scm.com/docs/git-worktree), [Git LFS](https://git-lfs.com/), [GitHub rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets).
