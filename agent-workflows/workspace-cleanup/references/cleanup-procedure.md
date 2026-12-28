# Cleanup procedure

Use this reference for the step-by-step sequence behind the [workspace cleanup](../SKILL.md) skill. It assumes the user has already named the file classes and roots to clean.

## Scope table

| Requested class | Example match | Default handling |
| --- | --- | --- |
| Office lock | Basename begins with `~$` | Remove only when the user asked for lock cleanup and no active session requires it. |
| Temporary file | `.tmp` suffix | Remove only when explicitly named; contents can still be recoverable. |
| Shortcut | `.lnk` suffix | Treat as a pointer, not as the target. Remove only when explicitly named. |
| Empty directory | No entries after selected cleanup | Prune bottom-up; never remove a non-empty directory. |

Other classes (for example backup files, editor swap files, or OS metadata files) follow the same rule: remove only when the user names the class explicitly. Never treat a vague folder name as a deletion pattern.

## Execution sequence

1. Enumerate all candidate paths within the approved roots without following symlinks.
2. Count candidates by class and root; inspect samples.
3. Remove only the approved candidate classes.
4. Walk directories bottom-up and remove directories only when enumeration confirms they are empty.
5. If permissions must be adjusted, save exact modes first and restore them after cleanup.
6. Rescan for remaining candidates and report the final count.

## Reporting

Report counts removed and remaining, grouped by class and root, plus any skipped entries and why. Include representative paths so the user can verify the deletion set matched the request. If the rescan finds candidates that were not in the approved set, leave them in place and list them separately.
