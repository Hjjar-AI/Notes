# Repository consolidation and history preservation

[Git index](README.md) · [Advanced administration](repository-administration.md)

The historical guide was extracted from the Lects Git and work-log records. Those records describe consolidating components while retaining earlier histories. Treat their old repository names, backup locations and commit IDs as historical evidence, not your current repository state. This is a review workflow; it does not authorize a consolidation or history rewrite.

## Establish what must survive

Inventory each independent repository, branch/ref, remote, submodule/worktree pointer, uncommitted diff, untracked/ignored file and external dependency before changing layout. Record source tips and component destination paths. Save unpublished work separately: a commit/ref backup does not preserve arbitrary working files.

A Git bundle can retain specified refs and reachable objects. Verify its prerequisites and refs with `git bundle verify` and `git bundle list-heads`. It does not contain the working tree, repository configuration/hooks, credentials, or external LFS contents. Keep non-Git recovery copies where required. Copying a nested `.git` pointer without its referenced common directory is not a standalone repository backup.

## Review the resulting graph and tree separately

Choose whether original commit IDs must remain reachable, whether historical paths must be rewritten into prefixes, or whether retaining source bundles plus a new snapshot meets the requirement. These are different outcomes. Moving only the latest source tree into a subfolder does not rewrite older commits to that subfolder, and retaining ancestry does not prove current files match the intended delivery.

An `ours` merge strategy can join ancestry while retaining the current tree; it does not import the other repository's files. Do not use it as a generic content-import recipe. Compare the resulting tree, tracked files and source-tip reachability independently. Establish intentional root-config, ignore-rule and license ownership when components disagree.

Remove a nested repository from a planned ordinary-folder layout only after its independent history/work is safely retained and the parent tracks the actual intended files. Gitlink mode `160000` represents a submodule pointer, not its contents. Check staged modes and ignored paths explicitly; broad `git add` can omit ignored source or accidentally stage local credentials/generated artifacts.

## Preserve usable operations

Update scripts, working directories, docs links, CI paths and release boundaries to the resulting structure. A multi-folder editor workspace alone does not make separate repository changes atomic. Keep source maps and recovery locations readable to the next maintainer.

Review graph reachability, tree differences, renamed-path history limitations and remotes before retiring any source repository. Keep destructive cleanup and remote publication as separate deliberate actions. [Recovery](daily-work-and-recovery.md) · [history rewrites](history-rewrites-and-secret-cleanup.md).

Sources include the Lects [repository guide](../../IT%20Projects/Lects/docs/git.md) and [work log](../../IT%20Projects/Lects/docs/work-log.md). See the [Git bundle documentation](https://git-scm.com/docs/git-bundle), [merge strategies](https://git-scm.com/docs/merge-strategies).
