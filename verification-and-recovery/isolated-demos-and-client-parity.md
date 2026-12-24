# Verify isolated demos and cross-client parity

## Decide what is shared

Write down which product behavior is shared across clients and which belongs to one platform. Trace the contract from source model and service through target screens, storage and exports. If replacing a desktop or legacy implementation, inventory its behaviors and record which to carry forward, adapt, defer or retire. Preserve old data or format compatibility where that is part of the accepted policy.

Use repeatable fixtures beside the interface they exercise. Label demo records as synthetic and separate demo storage, accounts, network, and publication routes. A demo can share screens and validation while using a separate transport and state store. Check for an explicit exit/reset and exercise errors such as interrupted save, expired session or lost acknowledgement safely.

## Compare a workbook with its replacement

Build the inventory around user actions and outputs. Start with worksheet events, buttons, forms, shortcuts and export commands. Trace each entry point through the data or formula it touches and the state it saves. Record hidden state and scheduled actions when they affect an observable workflow. A callable macro can be a user workflow, an internal helper, or an old debugging shortcut.

For each action, check the replacement's equivalent outcome from the user's perspective. Give it a status such as equivalent, partial, missing, intentionally different, or internal only. Record a short source location on both sides and label the basis for the finding. A source comparison can establish that handlers exist. Run representative synthetic inputs separately to verify behavior, data changes or print and export results. Keep the original workbook and extracted code in project storage.

## Qualify the actual claim

| Claim | Example check |
| --- | --- |
| Shared contract | Replay the same approved fixture and compare meaningful fields, authorization and errors |
| Native or browser fit | Exercise representative tasks on the intended build, locale and input method |
| Output parity | Compare equivalent records and logical output, review fonts/pagination in each renderer |
| Transport interoperability | Round-trip an owned, synthetic case across independent clients and keep run receipts |
| Migration or replacement | Read the supported earlier state and verify its expected successor, with recovery checks |

A shared fixture establishes only the paths it runs. When collecting evidence, record exact variants, selected scenario, fixture identity, saved output and environment. Keep render differences and unresolved real-device or live-service gates visible. [Test scope and evidence](verification-test-scope-evidence-and-recovery.md)

## Verify live transport and cleanup independently

Use an explicitly owned dummy project or destination. Record what each client actually created, submitted and read back. For artifacts intended to round-trip unchanged, compare a public-safe fixture hash or the exact bytes at both ends. Verify that the receiving client can open and use the result. An offline fixture pass, live connection, exact artifact transfer, and cross-client UI acceptance establish different outcomes.

Tie cleanup to the identities created during the rehearsal and record each requested action's result. An unpin changes discoverability. Deletion and access revocation need their own confirmation. If a provider refuses an action, retain the refusal alongside any successful compensating action. Keep exact live destination identifiers and raw receipts in the adopting project's private evidence.

The workbook comparison and dummy transport procedures were informed by ShiftReport's October and November 2026 project-local reviews. The project's verification record describes the scope of its own runs.

Sources include Aqaqeer demo catalog, ShiftReport desktop and interop verification, Mukhtabir Android demo and recovery, and Musajjil's historical desktop review. The last source illustrates review classification and is a historical record.

## Building a demo and a parity map

**Demo.** Install it beside the real app under its own ID. Share the screens and swap only the controller and storage: memory-only data, fake snapshot and receipts, no network or session services. Mark every exported page DEMO, keep only cosmetic settings, and add a memory adapter whenever a shared contract gains an action.

**Parity map.** Name one client as the behavior reference. For each function record the owning source on the reference side, the matching entry point on the other side, and what is deliberately excluded. A source map shows coverage, not that the behavior was tested.

**Interop.** Commit only synthetic fixtures with a generator script. Claim two-way file compatibility only after both directions ran; a skipped reverse check is not a pass. Run live transport tests only against a designated disposable account, with a receipt that you inspect before repeating.

*From project documents supplied on 23 December 2026; not re-tested here.*

## Sample data that looks real

If a demo uses real product names (for example medicines), verify name, strength and form against an authoritative label and record the source and review date. State that stock, expiry and other values are fictional, add no dosing or treatment advice, and leave brand names blank. A fresh process should return the demo to its least-privileged mode.

*From Aqaqeer documents supplied on 23 December 2026; not re-tested here.*
