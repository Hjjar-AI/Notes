# Review GitHub workflows

## Inventory the implementation

Read the workflows, composite actions, scripts, package markers, version authority, artifact consumers, and repository controls. Name the selected checkout and scope. Inspect branch protection, costs and optional services only through the appropriate current account context. For static review, record where repository settings could only be inferred from source. [GitHub repository controls and CI provenance](../Git/github-repository-and-ci.md)

| Review lens | Questions to resolve |
| --- | --- |
| Triggers and required checks | Which refs and paths produce each named check? Can a filtered required check remain pending? Which inputs are typed values and which arrive as strings? |
| Permission and trust | Which jobs can write, read secrets, access a private artifact or use a production environment? Which inputs come from untrusted refs or text? |
| Execution and cost | Which jobs can share source checks, caches or a matrix? Where do rate limits, startup time or runner availability constrain parallelism? |
| Dependencies and integrity | Are the toolchain, third-party actions, wrappers and reusable helpers traceable? Can a proposed dependency upgrade violate the minSdk or build floor? |
| Artifacts and releases | Which run, attempt, commit and artifact digest are needed by signing or publication? How do retention, retries and version allocation interact? |
| Local tooling | Which hooks, editor settings and outputs are shared intentionally? Which commands or paths vary by OS or workstation? |

## Trace one path end to end

Start at a specific run trigger and follow its job guards through outputs, artifact upload/download, permissions and cleanup. For example, when a build feeds signing, trace the exact artifact ID, expected APK identity, source commit and certificate. Reconcile the version reservation before retrying a failed job. For concurrency, distinguish replacing a pending run from canceling an active one. Use current workflow documentation when selecting queue behavior. [GitHub Actions concurrency](https://docs.github.com/en/actions/concepts/workflows-and-actions/concurrency)

## Build reviewable gates

Use a cheap PR gate where the project wants feedback for every PR, including automated dependency updates. If path filters govern individual jobs, verify the aggregate required check still reports on unaffected PRs and checks dependencies that did run. Keep heavy, privileged or costly work on an explicit trigger. Choose runner, scheduling and retention policy in the repository.

Read YAML with a parser, keep general policy rules separate from project-specific required job contracts, and run the project's pinned lint tool once where appropriate. Review full action SHAs and check they match the reviewed upstream tags and runtime. Check that update tooling watches the intended workflow, local composite-action locations and the actual lock or pinned requirements files. Record findings against the exact files and version consulted.

## Report changes that can be checked

For each finding, record the source location, observable effect, suggested change and confirming check. Mark hosted-only claims separately from static findings. Separate workflow file quality from the actual repository settings and runtime behavior. Link to the smallest source-only check, then the smallest relevant hosted or runtime check if authorized.

Source material includes the [GitHub workflow review skill](GitHub%20Workflow%20Review/SKILL.md), the [Aqaqeer workflow instructions](../../IT%20Projects/Aqaqeer/.github/AGENTS.md), the [Mukhtabir historical workflow audit](../../IT%20Projects/Mukhtabir/Android/docs/guides/workflow-audit.md) and [ShiftReport Git operations](../../IT%20Projects/ShiftReport/docs/guides/android/git-and-github.md). The workflow review materials also include an [audit checklist](GitHub%20Workflow%20Review/references/checklist.md), [pitfalls](GitHub%20Workflow%20Review/references/pitfalls.md), [examples](GitHub%20Workflow%20Review/references/snippets.md), [editor and OS notes](GitHub%20Workflow%20Review/references/editor-and-os.md), and a [read-only inventory helper](GitHub%20Workflow%20Review/scripts/audit_repo.py).
