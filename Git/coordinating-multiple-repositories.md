# Coordinate changes across repositories

[Git index](README.md)

title: GitHub Workflow for Quiz Repositories
created: 2026-10-13 17:11:48Z
---

# GitHub Workflow for Quiz Repositories

[All Git guides](README.md) · [PRs, CI, and releases](github-repository-and-ci.md)

This note keeps the project-specific repository map and coordination rules. Shared setup, editor, recovery, and administration procedures live in their focused guides.

## Identify the repositories and shared branches

List the frontend, backend, and Android checkouts and their active base branches. Confirm the remote, default branch, access, and reviews in each. The October 2026 Quiz notes used `main` across three independent repositories. This describes the October 2026 convention. Consult the current project guides for the exact remote names and rules.

Sources include the earlier Quiz coordination notes and the current Mukhtabir [Android Git guide](../../IT%20Projects/Mukhtabir/Android/docs/guides/git-and-github.md), [backend documentation](../../IT%20Projects/Mukhtabir/backend/docs/README.md), and [frontend documentation](../../IT%20Projects/Mukhtabir/frontend/docs/README.md).


## Start a change in one repository

Check the selected VS Code repository and terminal directory. Preserve existing edits before switching branches.

```bash
git remote -v
git status --short --branch
git switch main
git fetch --prune origin
git merge --ff-only origin/main
git switch -c feat/short-description
```

Make the change, perform the authorized project checks, stage only intended paths, inspect the staged diff, then commit and push the feature branch. Open the PR against that repository's confirmed base branch. See the [daily workflow](daily-work-and-recovery.md) and [PR guide](github-repository-and-ci.md).

Keep branches short-lived. Prefixes such as `feat/`, `fix/`, and `docs/` describe their purpose. If integration diverges, follow [merge/rebase guidance](branches-and-conflicts.md); do not solve an ordinary rejection with a force push.

## Coordinate frontend, backend, and Android

Each repository has its own commit graph, PR, checks, and release. Matching branch names do not connect them, and one repository cannot atomically commit changes to the other two.

For an API contract or shared behavior change:

1. Identify the affected clients and backend, prerequisites, and compatible rollout order.
2. Link related PRs. State the API/field expectations and how older deployed clients behave.
3. Keep each repository's diff and validation in its own PR.
4. Review hosted checks in each repository and verify the required checks actually ran.
5. Record the deployed commit or release for every affected component. A merged source change does not establish deployment.

Inspect the fetched shared tip independently in each clone:

```bash
git remote -v
git status --short --branch
git fetch --prune origin
git log -1 --oneline origin/main
```

Use separate [worktrees](daily-work-and-recovery.md#work-in-parallel-with-a-linked-worktree) for an urgent second branch within one repository. Worktrees do not replace the independent clones needed for the other projects.

## Review, protection, and releases

Use the repository's own CI jobs and release policy. Only require checks that exist in that repository. Verify `main` rulesets, required approvals, force-push restrictions, and bypass permissions on GitHub; these notes do not enable them.

Create each release tag from its reviewed source commit and document compatibility with the other components. Do not assume all three projects need the same release version or simultaneous deployment. See [tags and releases](github-repository-and-ci.md#tags-and-releases).

After merge, update clean local `main` and remove an obsolete feature branch only after verifying its content is merged. Squash merging can prevent the normal ancestry-based deletion check from succeeding; see [branch cleanup](branches-and-conflicts.md#branch-cleanup-and-forks).

## Recovery and historical rewrites

Use [Undo and Recovery](daily-work-and-recovery.md) for routine mistakes. Earlier project notes describe replacement of Quiz histories with initial commits; that is historical context, not verified current state. Preserve local work in old clones and inspect ancestry before transferring changes. Follow the [history guide](history-rewrites-and-secret-cleanup.md) for a separately coordinated rewrite; avoid reconnecting replaced history.
