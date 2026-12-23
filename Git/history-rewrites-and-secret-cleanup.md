# History Rewrites and Secret Cleanup

[All Git guides](README.md) · [Routine undo](daily-work-and-recovery.md)

History cleanup changes commit IDs and can disrupt clones, pull requests, tags, signatures, and automation. Use ordinary follow-up commits for routine fixes. The procedures here are reference material; they do not authorize a rewrite of any repository.

## Choose the response

| Problem | Response |
| --- | --- |
| Unwanted file only staged | Unstage it and add an appropriate ignore rule |
| File added in the latest unpublished commit | Remove it from the index, then amend after reviewing staged content |
| Generated files in shared history | Usually untrack them in a normal commit; weigh actual cost before rewriting |
| Published credential | Revoke/rotate first, investigate exposure, then assess historical cleanup |
| Deliberately replace an entire history | Agree scope and preserve a verified snapshot and independent backup |

## Credential incident

1. Revoke or rotate exposed credentials immediately. Update services and local configuration that use them. Check relevant access/usage logs.
2. Remove the credential from active source and configuration templates. Add the necessary ignore rules; `.env.example` must contain placeholders.
3. Identify every affected path, former filename, branch, tag, PR, and collaborator clone. Deleting a file in a new commit leaves earlier versions accessible.
4. Decide whether historical removal is required and coordinate its impact. Follow the host's sensitive-data procedure for cached views and PR references.
5. After cleanup, verify active refs, collaborator recovery, and credential replacement. Rewriting does not erase forks, backups, downloaded copies, or caches everywhere.

For an actual `.env` tracked in the current commit:

```bash
git rm --cached -- .env
git add -- .gitignore
git diff --staged
# If the latest commit is unpublished and is the only affected commit:
git commit --amend --no-edit
# Otherwise make a normal cleanup commit, then plan historical removal separately.
```

Check the ignore pattern with `git check-ignore -v --no-index -- .env`. A filename check alone does not prove no secret exists elsewhere. Do not print credential values into logs while investigating.

## Preflight for any shared rewrite

- Agree the exact repository URL, refs, removal goal, and maintenance window with the owners and collaborators.
- Back up the repository and all important uncommitted, untracked, and ignored files independently. A backup branch alone misses those files and still lives in the same repository.
- Verify backup contents and readability, not just archive size. Restrict access because it may contain secrets.
- Record each target ref's full remote object ID before rewriting. A SHA placeholder below must be replaced with that recorded value.

```bash
git status --short --branch
git remote -v
git branch -avv
git tag --list
git ls-remote origin refs/heads/main
```

If a remote ref changes after recording it, stop and reconcile. Do not broaden a force push to get past rejection.

### Additional Git-native backup

```bash
git bundle create ../repo-before-rewrite.bundle --all
git bundle verify ../repo-before-rewrite.bundle
```

A bundle includes selected reachable objects and refs. It does not capture the working tree, index, repository configuration/hooks, untracked files, or external LFS payloads. It supplements a file backup. Keep it private if old history contains credentials; verification of the bundle is not verification of the missing local-file backup.

## Remove a path with git-filter-repo

Use the current supported `git-filter-repo` instructions and a fresh disposable clone. The example targets a root `.env`; add all relevant historical paths explicitly. It does not remove copies of the same secret embedded in other files.

```bash
git clone --mirror REPO_URL repo-cleanup.git
cd repo-cleanup.git
git filter-repo --sensitive-data-removal --invert-paths --path .env
```

The sensitive-data option requires a compatible tool version. Follow the linked documentation for installation and supported options. Review the tool's output, rewritten refs, path history, and a suitable secret scan. Filtering can remove `origin` as a safeguard; check `git remote -v` before deliberately restoring the verified URL.

Publish only the refs in the agreed plan, with an explicit expected old object ID:

```bash
# Add origin only if the tool removed it:
git remote add origin REPO_URL
# Replace EXPECTED_OLD_MAIN_SHA with the full recorded remote object ID:
git push --force-with-lease=refs/heads/main:EXPECTED_OLD_MAIN_SHA \
  origin refs/heads/main:refs/heads/main
```

This example updates only `main`. It is incomplete if other branches/tags retain the sensitive content. Enumerate and handle them individually; coordinate host-controlled PR refs with the host. Follow GitHub's procedure for full sensitive-data removal rather than assuming a successful branch push completes it. Do not blindly use `--mirror`, `--all`, or bare `--force`.

## Replace history with one approved snapshot

First confirm that losing useful history is intended. Prefer a separate directory so the original clone and its metadata remain available.

The old guide used `git switch --orphan` followed by `git add -A` as though tracked working files would remain. **`switch --orphan` removes tracked files from the working tree.** It cannot be used as that snapshot-preservation recipe.

One explicit export approach, from a clean source repository whose intended snapshot is already committed:

```bash
# Substitute the reviewed commit ID; choose new, unused output paths.
git archive --format=tar --output=../repo-snapshot.tar SNAPSHOT_COMMIT
mkdir ../repo-snapshot
tar -xf ../repo-snapshot.tar -C ../repo-snapshot
cd ../repo-snapshot
```

The export contains tracked content from that commit and honors archive attributes such as `export-ignore`. It omits untracked/ignored files, submodule contents, and Git metadata. LFS handling must be checked separately. Verify the export against the approved snapshot; if these restrictions omit needed content, prepare and verify an explicit copy instead.

Review files and ignore rules, then create the new root:

```bash
git init -b main
git add -A
git status
git diff --cached --stat
git diff --cached
git commit -m "Initial commit"
git rev-list --parents -n 1 HEAD
git remote add origin REPO_URL
```

The `rev-list` output should contain only the new commit ID, with no parents. Verify the staged file set and secret handling before committing; broad staging is acceptable here only after inspecting the isolated snapshot.

Publish the new root only after the agreed preflight and review:

```bash
git push --force-with-lease=refs/heads/main:EXPECTED_OLD_MAIN_SHA \
  origin HEAD:refs/heads/main
```

Keep the old clone and protected backup until recovery and verification are complete. This replaces only the named branch; other refs still need separate decisions. Do not delete `.git` to save a few setup commands.

## Verify and coordinate recovery

```bash
git ls-remote origin refs/heads/main
git log --oneline main
```

Compare the remote ID with the reviewed local result and check relevant tags/default branch on the host. Have collaborators preserve their work and reclone; transfer necessary local changes carefully without merging the old contaminated history back. Update PRs and automation that refer to old IDs. Keep branch protections intact unless a specific authorized change is necessary.

Historical Quiz notes described an earlier initial-commit reset and an outstanding rotation concern. They are **not a current repository status report**; no live repository or credential state was checked in this editorial pass.

## References

[GitHub sensitive-data removal](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), [git-filter-repo](https://github.com/newren/git-filter-repo), [git-switch orphan behavior](https://git-scm.com/docs/git-switch), [git-archive](https://git-scm.com/docs/git-archive), [git-push leases](https://git-scm.com/docs/git-push).
