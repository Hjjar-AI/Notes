# Testing tools

[reconcile_junit.py](reconcile_junit.py) merges an initial test run with its retries. The latest result per test wins, and every earlier result stays in `history`.

```bash
python3 tools/testing/reconcile_junit.py run-1 retry-1 --expected inventory.txt
```

It exits 0 only if something ran, nothing expected is missing and every latest result passed. `--expected` checks names across all suites, so verify each variant separately when both must run. A retry that passes does not explain the first failure.

*Generalized from an Aqaqeer script supplied on 23 December 2026.*

[telegram_preflight.py](telegram_preflight.py) checks that a test bot and group are safe to use: private group, bot is administrator with pin rights, no existing pin or webhook. It is read-only and exits 0 only when all pass.

```bash
python3 tools/testing/telegram_preflight.py telegram-test-config.local.json
```

When a live test writes to the group or a phone, make each cleanup step independent: one failed delete must not skip removing the credential file.

The other scripts here are listed in the [reference script guide](../reference-scripts.md).

*Adapted from an Aqaqeer script supplied on 23 December 2026.*

## All files in this folder

- [reconcile_junit.py](reconcile_junit.py)
- [resolve_evidence.py](resolve_evidence.py)
- [run_step.py](run_step.py)
- [telegram_cleanup.py](telegram_cleanup.py)
- [telegram_preflight.py](telegram_preflight.py)
- [verify_aead_vectors.py](verify_aead_vectors.py)

[Tools index](../README.md)
