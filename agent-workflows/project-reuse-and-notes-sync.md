# Turn project knowledge into a shared Notes library

[Agent workflows](README.md) · [Project reuse review](../library/project-source-review.md) · [Daily Git work](../git/daily-work-and-recovery.md)

Use this procedure when several repositories contain useful scripts, setup notes, and working rules that should be available from one place. It covers discovery, extraction, verification, project cross-links, branch cleanup, and an offline Git clone.

## 1. Inventory the workspace

From each project repository, record its root, revision, current branch and working changes. An umbrella folder may contain several separate Android, frontend and backend repositories. Treat each as its own Git checkout.

```sh
git rev-parse --show-toplevel
git status --short --branch
git rev-parse HEAD
git ls-files
```

1. Read the root `AGENTS.md`, the current handoff, plan and validation record. Review nested instructions in app, docs, release, and hidden workflow folders. Respect the project's execution limits while reviewing material.
2. Inventory Markdown, scripts, JSON/YAML configuration, shell and editor helpers, and templates. Group files by use. Prioritize entry points and the source that actually implements each procedure.
3. Review local shared-tool directories only within the requested scope. Treat installed applications, active caches, private paths, credentials, signing keys, account records and generated outputs as separate from reusable guidance.
4. Save an item-level decision for each candidate you examine in detail. [Narrow source review packets](source-review-packets.md) and [repository instructions and handoffs](instructions-and-handoffs.md) show how to preserve source context without exporting a whole checkout.

An item can belong in one of four places.

| What you found | Where it goes |
| --- | --- |
| A portable procedure with a canonical guide already in Notes | Extend that guide with any unique steps, then link it from the project. |
| A useful script, config or template with hard-coded identifiers | Extract the generic core, make project values explicit inputs, and provide synthetic examples. |
| An exact version pin, supported variant, production contract, local command or acceptance result | Keep the authoritative copy in the project or workstation. |
| An obsolete duplicate or retired guide | Recover unique material into the current guide, update incoming links and check the old version is retained before an authorized removal. |

## 2. Extract a usable guide or tool

1. Search the Notes index and related topics before adding a file. Build on a maintained guide where possible. If a folder is a distributable skill or kit, read its own instructions and preserve the package entry point.
2. Give the procedure prerequisites, exact example inputs, expected output, failure cases, and a way to verify the result. Use project-neutral wording and synthetic data. Label the source review and execution limits in a short provenance note.
3. For scripts, expose the parameters the adopter must supply. Keep read-only checks read-only. Report actionable failure locations and return an exit code that a caller can use. Keep private records out of diagnostics and example files.
4. Link new guides and tools from the folder index. Leave application-specific behavior and run receipts with the application.

Examples of this pattern in Notes:

| Tool or guide | What was generalized |
| --- | --- |
| [Android string locale preflight](../tools/android/string-locales.md) | Source-set resource and locale checks that can run before Gradle. |
| [Contributor CSV preflight](../tools/data-import/README.md) | A sample JSON column contract and safe structural validation for a synthetic CSV. |
| [Offline artifact verification](../tools/release/artifact-verification.md) | Compare a downloaded file to a trusted record of name, size, SHA-256 and source revisions. |
| [Starter AGENTS template](../tools/templates/AGENTS.example.md) | Entry points, ownership, preserved work and scoped verification. |
| [Shared Android toolchains](../android/build-and-toolchains/android-toolchains-shared-sdks-and-gradle-caches.md) | Command-line setup, wrapper archive checks and safe cache review. |

## 3. Replace duplication in the source repositories

1. Open the source project's index and relevant topic guide. Compare the full local passage with the published Notes destination. Keep the project's values and the facts that would otherwise be lost.
2. Replace obsolete workstation URLs or repeated tutorials with a descriptive link to the maintained remote guide. An offline reader can find the same guide by its repository-relative path in a local Notes clone.
3. For a cross-project guide, keep local links to live workstation rules and retained receipts where they already belong. Add a link to Notes for portable practices. Keep credentials, configuration backups, installed binaries and working caches in their original locations.
4. Check incoming links before removing a duplicate. Preserve useful section anchors, or update each reference in the same pass. Review the diff against the starting working tree so unrelated edits survive.
5. For a dated audit or archive, recover reusable method into the current guide and keep material evidence in its evidence record. Remove the old copy only after checking its references, retention and authorization.

## 4. Verify the edits and publish the library

Run the standard Notes checks from the library root.

```sh
git diff --check
python3 tools/maintenance/check_links.py
python3 tools/maintenance/check_snippets.py
```

Exercise new tools with synthetic inputs. Include a passing example and failures such as missing translations, malformed CSV, missing columns and incorrect artifact digests or revisions. Separately verify the remote Notes paths and anchors referenced from project documents. A Markdown or source pass establishes its stated scope. Android builds, device runs, application suites and live operations have their own acceptance gates.

Before a public commit, review the exact staged diff for tokens, credentials, private paths, identifying data and accidentally copied logs. Stage only the intended guides and examples. Publish under the Notes branch policy. For local-only project edits, report which worktrees changed and leave the remote project repositories as they are until you are asked to publish them.

## 5. Consolidate branches while retaining all commits

Use this procedure when the repository owner requests one surviving branch. The example uses `Final` as the integration branch and `topic/example` as an already reviewed side branch. If the published default is different, resolve the default and repository policy first. See [branches and conflict resolution](../git/branches-and-conflicts.md) and [history preservation](../git/repository-consolidation.md).

```sh
git status --short --branch
git fetch --prune origin
git ls-remote --symref origin HEAD
git ls-remote --heads origin
git rev-list --left-right --count origin/Final...origin/topic/example
git log --oneline origin/Final..origin/topic/example
git diff --stat origin/Final...origin/topic/example
```

1. Save each exact remote branch tip before changing anything. In the two-column count above, the right column reports unique commits on the side branch.
2. If a side branch has unique commits, review its diff and integrate it according to repository policy. Preserve the original commits in the merge graph when that is the required outcome. Resolve conflicting changes and verify both the merged tree and its ancestry. For a branch already reachable, no additional merge is required.
3. Publish and fetch the updated integration branch if it changed. Verify **every** saved side-branch tip individually against the published integration tip before deleting refs.
4. Delete only the authorized branches. Bind each deletion to the exact reviewed SHA so that a newer commit is not removed by accident. When deleting multiple reviewed refs, use an atomic push with a separate lease for each ref. If a lease fails, fetch and review again.
5. List remote heads again and recheck all saved tips against the surviving branch. Prune stale tracking refs in each local clone when it next syncs.

One reviewed branch example. Substitute the actual captured tip and branch.

```sh
branch='topic/example'
tip=$(git rev-parse "refs/remotes/origin/$branch")
final_tip=$(git rev-parse refs/remotes/origin/Final)
git merge-base --is-ancestor "$tip" "$final_tip" &&
  git push --atomic "--force-with-lease=refs/heads/$branch:$tip" origin ":refs/heads/$branch"

git ls-remote --heads origin
git fetch --prune origin
git merge-base --is-ancestor "$tip" refs/remotes/origin/Final
```

An ancestry check proves the earlier commits remain reachable. Review the final tree separately when the request depends on retaining particular files or edits.

## 6. Clone for offline reading and sync later

Clone into a new destination. A normal Git clone stores history, refs and configuration inside `.git`. A downloaded ZIP typically has only the working files. The following path is illustrative and can contain spaces.

```sh
git clone --branch Final https://github.com/OWNER/REPOSITORY.git "/path/to/IT Projects/Notes"
cd "/path/to/IT Projects/Notes"
git rev-parse --absolute-git-dir
git status --short --branch
git remote get-url origin
git branch -vv
```

Open the root `README.md` in a Markdown viewer or editor. Relative links work with the local files, and the standalone offline Python tools can run against examples without a network connection. Git status, history and local commits also work offline. A website linked from a guide still needs access if you want to open it.

When online, use a fast-forward-only update from the checkout.

```sh
git status --short --branch
git pull --ff-only
```

If Git reports divergence or an overlapping local edit, inspect the diff and history before merging or saving work. For your own local changes, stage only the intended files, review, commit, and push following the repository workflow. The remote URL and tracking branch identify where to sync. GitHub write authentication and permissions still apply.

## Source and verification record

Source metadata — distilled from a source-only review of the Munassiq workspace and neighboring projects, the Notes library and the shared Android workstation. The [item-level review](../library/project-source-review.md) records the source decisions. The implementation sequence was [reusable tools and audit consolidation](https://github.com/Hjjar-AI/Notes/commit/4ce614bc5c489887334e7b748e7ea74b1336021f), [command-line Android setup](https://github.com/Hjjar-AI/Notes/commit/73e944b), and [wrapper-download and cache-review guidance](https://github.com/Hjjar-AI/Notes/commit/ae631cf).

The three extracted tools passed 19 synthetic checks. Project documentation links were updated in 11 checkouts and two workstation guides. All four side branches already had reachable tips, and the remote was verified to contain only `Final` after deletion. The offline copy was created with `git clone` and inspected for its `.git` directory, `origin` remote and tracking branch. No app build, device run or workstation tool installation was part of this procedure.

A disposable Git exercise confirmed full clone and upstream detection, fast-forward sync, rejection of a stale deletion lease, and deletion of a merged branch after verification.
