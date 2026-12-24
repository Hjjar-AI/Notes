# Scoping an app for a small team

Questions to settle before building a tool for one department, shop or group, with tens of users. The examples show one answer each, not a rule.

[Software design](README.md)

## Questions that change the design

| Decide | Common choices | Example |
| --- | --- | --- |
| Where the data lives | A server; one owner device; an encrypted snapshot in a shared channel | A private Telegram group with one pinned encrypted snapshot (used in Aqaqeer, ShiftReport) |
| Who writes | One publisher at a time; last write wins; checked versions | Last write wins on purpose, so no merging or version comparison (used in ShiftReport); `If-Match` versions (used in Clinic) |
| What a record shows | Exact quantities; coarse states | Three states: available, low, out; no quantities, patients or prescribing (used in Aqaqeer) |
| Accounts | Individual accounts; shared connection file | No accounts: readers and administrators hold shared credentials, and limits are enforced only by the app (used in Aqaqeer) |
| Leaving the team | Disable an account; rotate shared secrets | Lockout needs token and key rotation; see [Telegram as a shared store](../networking/telegram/telegram-as-a-shared-store.md) |
| Device lock | Required; optional; none | No reader lock; administrator PIN once per device (used in Aqaqeer) |
| Language and layout | One language; bilingual; RTL | Arabic-only RTL interface with scientific names first (used in Aqaqeer) |
| Distribution | Store; direct APK; folder bundle | Direct APK (used in Aqaqeer); Windows and Linux folder bundles (used in Clinic) |
| Editions | One build; separate application IDs | Standard, demo and production IDs, with fictional demo stock (used in Aqaqeer, Munassiq) |
| Minimum platform | Oldest device in use | Android 7.0 rather than 6, so Network Security Config is available (used in Munassiq) |

## Keep decisions current

- Early ideas change. Record the decision that replaced each one, such as quantities becoming three states, or an expiring connection file losing its expiry (both happened in Aqaqeer).
- Record what the owner explicitly does not need, so reviews stop proposing it: no notifications, no editor provenance, no merging.
- Say which rules are newer when notes and repository instructions differ.
- Say which client is the behavior reference when there are several (e.g., Android in ShiftReport).
- Keep spare design tokens and component sizes only if the owner wants them, and record that they are intentional (used in ShiftReport, Quiz).

Related: [rules worth fixing early](project-invariants.md) and [choosing features](../design-and-documents/feature-selection-process.md).

*Examples come from project notes and documents up to 23 December 2026; not re-tested here.*
