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

A shared fixture establishes only the paths it runs. When collecting evidence, record exact variants, selected scenario, fixture identity, saved output and environment. Keep render differences and unresolved real-device or live-service gates visible. [Test scope and evidence](Verification%20-%20Test%20Scope,%20Evidence%20and%20Recovery.md)

## Verify live transport and cleanup independently

Use an explicitly owned dummy project or destination. Record what each client actually created, submitted and read back. For artifacts intended to round-trip unchanged, compare a public-safe fixture hash or the exact bytes at both ends. Verify that the receiving client can open and use the result. An offline fixture pass, live connection, exact artifact transfer, and cross-client UI acceptance establish different outcomes.

Tie cleanup to the identities created during the rehearsal and record each requested action's result. An unpin changes discoverability. Deletion and access revocation need their own confirmation. If a provider refuses an action, retain the refusal alongside any successful compensating action. Keep exact live destination identifiers and raw receipts in the adopting project's private evidence.

The workbook comparison and dummy transport procedures were informed by ShiftReport's October and November 2026 project-local reviews. The [project's verification record](../../IT%20Projects/ShiftReport/docs/status/current-state.md#flask-and-shared-formats) describes the scope of its own runs.

Sources include [Aqaqeer demo catalog](../../IT%20Projects/Aqaqeer/docs/demo-data.md), [ShiftReport desktop and interop verification](../../IT%20Projects/ShiftReport/docs/guides/desktop/testing-and-interop.md), [Mukhtabir Android demo and recovery](../../IT%20Projects/Mukhtabir/Android/docs/guides/offline-and-recovery.md), and [Musajjil's historical desktop review](../../IT%20Projects/Musajjil/docs/PYTHON_LOGIC_REVIEW.md). The last source illustrates review classification and is a historical record.
