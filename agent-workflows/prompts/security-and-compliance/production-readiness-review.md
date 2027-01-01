# Production readiness, for the AI reviewer

Decide whether this application can be installed for a paying customer and supported afterwards. Run it after the [security audit](security-audit-review.md), and obey the same rules: prove findings, work on a copy with synthetic data, answer every item PASS / FAIL / NOT APPLICABLE / NOT CHECKED, and change nothing until I approve.

## About this project

- **What the customer receives** (installer, container image, hosted service, APK, desktop bundle):
- **How it is installed** and who does it:
- **Where it runs** (customer machine, our server, a cloud platform):
- **Previous version** that updates must come from:
- **Number of customers and users expected**, and the busiest realistic day:
- **What a failure costs** (money, records, clinical or legal consequence):
- **Who supports it**, with what hours and what access:

## Rules specific to this review

1. A check is PASS only with evidence: a command, a test, a screenshot, a log line, or a documented run. "It should work" is NOT CHECKED.
2. Every upgrade, backup and restore test runs on a copy with synthetic data of a realistic size.
3. Where a test would destroy the only copy of something, stop and tell me instead of proceeding.
4. Judge the product I can actually deliver, not the architecture I intended.
5. Anything a customer will have to do themselves (rotate a key, open a port, take a backup) counts as a support risk. List those separately.

## 1. Install and update

- [ ] P1. A clean machine can be set up by following the written instructions only, without asking me anything.
- [ ] P2. Installation has no default password: the first run forces each customer to create their own administrator account and secrets.
- [ ] P3. An update from the previous released version keeps all data — tested on a copy with old data, and the before-and-after record counts are shown.
- [ ] P4. A failed update can be rolled back, and I have seen the rollback performed.
- [ ] P5. Older installed clients (mobile or desktop) still work with the new server, or they display a clear message telling the user to update.
- [ ] P6. The installation does not depend on my machine, my developer keys, my local paths, or an internet connection at install time unless stated.
- [ ] P7. Uninstalling leaves no service running and no personal data behind, or the instructions say exactly what remains.

## 2. Not losing data

- [ ] P8. Backups run automatically on a documented schedule.
- [ ] P9. A failed backup is noticed by someone, not only by the log.
- [ ] P10. A restore from backup has been performed successfully, and the time it took is recorded.
- [ ] P11. A power cut or a hard restart during normal use does not corrupt data, and the service comes back by itself.
- [ ] P12. A crash during a write leaves no half-written record that the application later serves as valid.
- [ ] P13. Two people editing the same record do not silently overwrite each other, or the last-write-wins behaviour is deliberate and documented.
- [ ] P14. Losing the network while saving does not lose the entry and does not create a duplicate.
- [ ] P15. Deletions behave predictably: soft delete or hard delete is a stated decision, and deleted data does not reappear on sync.
- [ ] P16. The database suits the number of concurrent users expected on the busiest realistic day, with headroom stated.
- [ ] P17. Disk growth is understood: logging, uploads, backups and database size over a year of realistic use.
- [ ] P18. A full disk produces a clear error and does not corrupt the database.

## 3. Running it

- [ ] P19. Users see clear error messages, and crashes are logged without personal data.
- [ ] P20. The application stays usable with several years of realistic synthetic data, and the slowest common screen is measured.
- [ ] P21. Dates, times, time zones, calendars and languages display correctly for the customer's locale, including right-to-left text and mixed numbers.
- [ ] P22. The customer can export all their data in a usable format, and data can be deleted when they ask.
- [ ] P23. The app shows its version number, and each release has a short change record.
- [ ] P24. Startup and shutdown are orderly: services start after dependencies, stop without data loss, and survive a reboot unattended.
- [ ] P25. The application fails safe when a dependency is down (database, mail, object storage): it degrades with a message instead of hanging or losing input.
- [ ] P26. Long-running work (reports, imports, exports, sync) does not block the interface and cannot be started twice by accident.

## 4. Operations and support

- [ ] P27. Health and error signals exist that a non-developer can check: a status page, a log location, or one command.
- [ ] P28. Logs rotate and are retained long enough to diagnose a customer report, without keeping personal data longer than justified.
- [ ] P29. Certificates, domain names and API keys have an owner and an expiry review; a lapsed certificate does not take the product down silently.
- [ ] P30. The resource limits are known: what happens at the CPU, memory, connection or rate limit, and whether the failure is graceful.
- [ ] P31. A support session can be run without taking a copy of the customer's database; if remote access is needed, it is time-boxed and logged.
- [ ] P32. There is a written answer for the three most likely support questions, and a named person for each.

## 5. Security handover

- [ ] P33. The security audit's Critical and High findings are closed, or accepted in writing with the reason.
- [ ] P34. Secrets are generated per installation, stored outside the code, and there is a documented way to rotate each one.
- [ ] P35. Third-party accounts used by the product (messaging platform, mail, payments, storage) are owned by the seller, not by a personal account of a developer, and their terms allow commercial use.
- [ ] P36. The customer is told, in plain words, what they are responsible for: their own backups if applicable, their passwords, their network, and their legal duties.

## 6. Licensing and distribution

- [ ] P37. Every dependency's licence is compatible with selling the product; GPL, AGPL, non-commercial and unknown licences are listed explicitly with their consequence.
- [ ] P38. Third-party code, icons, fonts and images have a recorded source and licence.
- [ ] P39. The distribution includes the licences and attributions it must include.
- [ ] P40. Store requirements are met if distributing through one: privacy policy, data safety declarations, permission justifications, account deletion path.

## 7. Release process

- [ ] P41. A release can be built reproducibly from a tagged commit, and the artefact's hash is recorded.
- [ ] P42. The release was installed and exercised on a clean machine, not only on the development machine.
- [ ] P43. A rollback artefact exists before the release is offered.
- [ ] P44. Known limitations are written down and given to the customer with the release.
- [ ] P45. The demo or trial path (if any) cannot be confused with a real installation, and cannot hold real customer data.

## Report

1. **Blocks a sale** — list, with the evidence and the smallest fix.
2. **Can wait, but must be scheduled** — list, with a proposed owner.
3. **NOT CHECKED** — list, with what you would need to check it.
4. **Support risks the customer will carry** — list, in language I can copy into a handover document.
5. Add a test for each fix where a test is possible, and show it failing before the fix.

Do not describe the product as "ready" or "production-grade". Say which of the 45 items passed, which failed, and what that means for a first customer.

Sources and checks: generalised in January 2027 from a private project checklist of 17 items, extended to 45 across install, data safety, operation, support, licensing and release. The proof rules and four-state answers are preserved. Adopting projects pin their own thresholds (acceptable downtime, user counts, retention) and record their own run evidence.
