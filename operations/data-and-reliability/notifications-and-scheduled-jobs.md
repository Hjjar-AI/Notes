---
title: Notifications and Scheduled Jobs - Delivery Guarantees
---

# Notifications and Scheduled Jobs - Delivery Guarantees

[Backend index](../../backend/README.md)

Separate creating an intent, selecting recipients, attempting provider delivery, device receipt, OS display and human reading. SMTP/FCM acceptance proves neither timely arrival nor reading, and a crash after provider acceptance but before local receipt persistence can cause a duplicate.

## Durable intent and current authorization

Commit notification intent with the domain transition where appropriate. Give occurrences stable deduplication identities; renew them when the schedule/assignee or logical event changes. Recheck active account/session, permissions, follows/mutes, cancellation and expiry before sending, not only at fanout.

Bind device installations to the intended account/session. Handle token rotation and authenticated ownership transfer; old-account work must not reach the new owner. Logout/revocation/bans can suppress future attempts, but accepted/in-flight provider messages cannot necessarily be recalled. Unbanning need not replay old work; define the product policy explicitly.

Lists, exports, logs and operator summaries should expose safe device metadata rather than raw tokens. Store server Firebase service-account JSON privately; Android client `google-services.json` is a different artifact and must not contain the server key.

## Retry, expiry and deduplication

Bound attempts, exponential backoff, provider retry delays and message expiry. Distinguish invalid device registration from a malformed payload: a generic provider 400 is not permission to delete a device token. The source FCM adapter removes tokens specifically for `UNREGISTERED` and terminates invalid-payload deliveries separately.

Use notice/device uniqueness and client `notice_id` deduplication, including notification tags where suitable. Those controls reduce duplicates; they do not create exactly-once delivery across crashes. No-device-at-fanout and later installation need a deliberate replay policy. Delivery-history retention is not an in-app inbox unless the product actually supplies one.

Expiry must reflect the event: reminders should not arrive after they become useless, rescheduling must suppress stale queued work, and canceled items should not retain sends. Retain stable occurrence identity across retries without duplicating real transitions.

## Time zones and quiet hours

Store instants with clear zones and request the phone's actual IANA zone. Define cross-midnight intervals and null/off values. Product policies such as “essential cannot be muted”, digest at 09:00, or quiet-hour delivery being silent rather than delayed are independent choices; do not copy them as universal defaults.

For a data-only Android design, the app can select a silent/default channel at **receipt time**, including delayed delivery, rather than relying on a stale send-time choice. Evaluate expiry and deduplication again on receipt. Background restrictions, permission denial, priority handling, connectivity and OS throttling can still delay/drop messages. Request permission contextually without blocking the underlying registration/reminder action when the product permits refusal.

## Scheduled workers

Run bounded batches with a non-overlap policy and per-job logs/maintenance records. One job's exception should not silently stop unrelated jobs. Configure virtual-environment executable, working directory, settings/environment, service user and private writable directories explicitly; a service/Task Scheduler PATH can differ from your terminal.

Installing an example systemd unit, enabling a timer, adding cron and starting a worker are separate operator actions. Preserve existing crontab entries; do not replace the whole crontab with an example. State schedule time zone and inspect the first actual run and failures. Development scheduler loops are not automatically production orchestration.

Drain/stop all relevant writers during offline recovery. Recovered old email/push queues can resend obsolete actions; the backup/restore design must explicitly suppress or reconcile them. A disabled provider should not consume durable work as though it sent successfully.

## Validation boundary

Source queues, synthetic provider doubles and local cron/unit syntax do not establish real SMTP inbox delivery, FCM receipt, channel behavior, token expiry, phone permissions or production scheduling. Use a designated synthetic environment under explicit scope; retain private receipts without publishing credentials. [Project source map](../../library/guide-sources-and-checks.md#historical-project-extraction).

Primary references: [Firebase HTTP v1 sending](https://firebase.google.com/docs/cloud-messaging/send/v1-api), [FCM error codes](https://firebase.google.com/docs/cloud-messaging/error-codes), [Android FCM reception](https://firebase.google.com/docs/cloud-messaging/android/receive-messages).
