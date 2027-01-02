# Write repository instructions and handoffs

## Put instructions where they apply

Begin with a short root `AGENTS.md` that names the entry points and links to the documents owning build commands, requirements, operations and verification. Add narrower files when a subtree has distinct contracts, such as signing, generated assets, clinical source import or a frontend/backend split. Identify projects, paths and enforceable ownership precisely. Shared examples may illustrate a convention. Exact toolchain paths, credentials and operating policy belong with the adopting project.

Use the [starter AGENTS template](../tools/templates/AGENTS.example.md) to draft the root file. Check for nested rules in hidden workflow directories and separately checked-out frontend, backend, and mobile folders. Read casing variants if a shorter entry point links to them. When extracting a rule, record where it applied and preserve product-specific values in that repository.

A useful instruction answers a recurring choice. Explain which source or helper owns the behavior, which files to inspect, what inputs a check needs, and what result it can establish. Keep one canonical procedure. A readme can link to it from multiple entry points.

## Keep operating rules, plans and evidence usable

| Document | Contents |
| --- | --- |
| Instructions | Durable boundaries, ownership, navigation and prerequisites |
| Build or operations guide | Commands with inputs, expected outputs, recovery and current toolchain |
| Plan or roadmap | Work still open, dependencies, acceptance criteria and decisions |
| Validation record | Checks performed, exact source/environment, evidence and outstanding limits |

Where access or execution depends on current authorization, describe the boundary in the handoff. Scope work to the requested project/activity. A source review, a local build and hosted/device checks can each have different prerequisites. Treat copied instruction files as reference material until reviewed for the new project.

## Leave a checkable handoff

For work that changes across rounds of files, examples, and owner comments, use the [iterative artifact review](iterative-artifact-review.md) to track the baseline and approved edits.

Record starting and current revision, working changes, evidence path and scope, blocking prerequisite, and the smallest next action. Tie each pass to the artifact and environment actually inspected. For a mixed failure, preserve the earliest failing step, completed results and the missing cases. Mention separately if the fix was only written, the retry ran, or the next acceptance step requires a person.

Example using synthetic values.

```text
Source: example checkout, commit 0123456789abcdef, documentation edits present
Checked: relative links and Markdown anchors
Pending: packaged example startup on the stated Windows target
Next action: use the package receipt to select the exact artifact and test account
Evidence: local verification receipt, with source and target recorded
```

Based on the documentation ownership and handoff patterns in Aqaqeer, Clinic backend, Clinic frontend, Lects, and ShiftReport. The [verification guide](../verification-and-recovery/verification-test-scope-evidence-and-recovery.md) covers evidence in detail.

<a id="source-documentation-ownership-and-verification-evidence"></a>

<a id="source-documentation-ownership-and-verification-evidence--documentation-ownership-and-verification-evidence"></a>

## Documentation Ownership and Verification Evidence

[Programming index](../software-design/README.md)

<a id="source-documentation-ownership-and-verification-evidence--keep-records-useful"></a>

### Keep records useful

Keep a short README/task index, durable setup/contracts/operations guides, a plan of remaining work, and a log of completed changes with limits. Move long dated reviews into an archive with links to current status. An archived unchecked item or old missing-feature finding must not silently become today's queue. Avoid duplicating whole manuals across clients; put shared contracts in one authoritative location and link each implementation's differences.

Read current source before adopting historical suggestions. Trace the actual production route → serializer/DTO → service/transaction → storage → caller/UI/error handling. Production exam/study code is application code; filenames alone do not make it an automated suite. Respect the project's explicit restrictions on suites, schema work, builds and version changes.

<a id="source-documentation-ownership-and-verification-evidence--review-parity-against-contracts"></a>

### Review parity against contracts

Inventory reachable screens, actions, pagination, roles, lifecycle states, input/response fields and exports across clients. An existing backend capability may need a missing native control rather than a new endpoint. Conversely, a client field does not establish server support. Compare exact omission/null/zero semantics, visibility/counts, accepted revision tokens, receipts, saved-slot acknowledgements and structured error reasons.

Use stable IDs for selection and conflict review; do not rebase by a renamed label. Follow cursors/pages rather than assuming the first autocomplete batch is complete. After deleting the last page, refresh/clamp against the actual server total. Failed reads retain prior readable results and the requested retry query without pretending they were refreshed.

<a id="source-documentation-ownership-and-verification-evidence--evidence-levels"></a>

### Evidence levels

| Evidence | Establishes | Does not establish |
| --- | --- | --- |
| Source tracing / link checks | Visible wiring and documentary consistency | Executed application behavior |
| AST / syntax parsing | Grammar for the inspected source | Imports, type/overload resolution or compilation |
| Extracted production helper with substituted dependencies | Behavior inside the stated harness | Whole application/HTTP/runtime parity |
| In-memory SQLite scenarios | Those database scenarios | PostgreSQL/MariaDB row-lock behavior |
| DOM emulation / supplied geometry | State and simulated DOM behavior | Browser layout, native focus, font rendering or accessibility |
| Compiled/packaged artifact | Completion of that authorized build | Installation, launch or end-to-end correctness |
| Device/browser/HTTP/concurrency observation | The exercised flow/environment | Exhaustive correctness or absence of all races |

Record exact scope, environment, source/artifact identity, substitutions, skips and remaining checks. Distinguish source-derived reproduction sequences from executed observations. A denied read-only probe does not prove a service is absent. An old full run and newer focused runs are separate evidence; do not silently sum duplicates or relabel them one current clean run.

Keep raw logs containing generated credentials or private records out of portable documentation. Report relevant sanitized failures and counts. If a dependency/parser is unavailable, record that limit without changing versions merely to make a check green.

<a id="source-documentation-ownership-and-verification-evidence--review-the-failure-boundaries"></a>

### Review the failure boundaries

Follow interruption before/after commit; response loss; account/server/route changes; source edits/deletion; expiry after waiting for a lock; canceled polling; legacy clients; missing historical snapshots; partial multi-stage saves; and external side effects followed by local failure. Check every writer, including admin/import/bulk paths, against shared version and lock policies. A transaction or client busy flag alone does not solve stale intent or disconnected-write uncertainty.

Validate rendering separately across RTL/LTR, narrow/short/large-text screens, keyboard/IME, themes, overlays, print/PDF and real device constraints. Choose the matrix from actual product requirements; counts of controls or source colors are not a usability certificate.

Sources: project AGENTS/Agents, current plans/logs and dated review/verification records across Clinic, Lects, Mukhtabir and ShiftReport. [Coverage](../library/guide-sources-and-checks.md#historical-project-extraction).

<!-- Original source metadata
---
title: Documentation Ownership and Verification Evidence
---
-->

## Authorization and execution rules worth stating

State these explicitly in a project's `AGENTS.md`, so an agent does not have to guess:

- **Separate approvals.** Migrations, automated tests, builds and packaging, version or dependency changes, staging and commits each need their own permission. Approval to build does not cover tests.
- **Reuse approval inside its scope.** "Continue" includes unfinished source and roadmap work. Ask only for missing scope or authority.
- **Preflight builds.** Check for other builds, IDEs and compilers, and compare free RAM and swap with the configured heaps. Defer if the machine is busy. Never kill other people's processes or clear their caches.
- **Do not poll hosted workflows.** When only hosted runs remain, record the run IDs, source commit and next checks, then stop. Resume when the owner says so.
- **Treat interrupted runs as incomplete.** A terminal test result alone does not prove that cleanup finished.
- **Separate source identities.** Record the qualified application commit apart from later CI or documentation commits.
- **Usage limits.** If a visible allowance is nearly used up, finish the current step and stop. Never guess a usage figure.
- **Never initialize, seed or restore real storage just to verify something.** A process or port probe does not prove the schema or login is ready.

One way to keep documents from drifting: allow only `README.md` and `AGENTS.md` at the root, give remaining work one file and dated evidence another, and let topic guides own durable setup and contracts. Remove resolved tasks, but keep unique decisions and the scope of past results.

*From project documents supplied on 23 December 2026; not re-tested here.*

## One home per concern in project documents

| Document | Owns |
| --- | --- |
| Requirements | Product rules and acceptance criteria |
| Architecture | Mechanisms as implemented |
| Build and release | Pinned commands, signing, version numbers |
| Operations | Recovery and administrator procedures |
| User guide | What the user taps, in the user's language |
| Plan | Remaining work, with IDs, dependencies and "done when" |
| Validation | Checks actually run, on which revision, and open gates |

Link instead of repeating. Update an existing checkpoint rather than adding a diary entry for each small change. Before handing off, remove superseded next steps and keep unresolved limits. Authorization and stops apply per activity and environment: permission for hosted runs does not resume local builds, phones or live services.

*From Aqaqeer documents supplied on 23 December 2026; not re-tested here.*
