# Aqaqeer (عقاقير) product requirements

Carried over from notes exported on 30 November 2026.

## Pharmacy availability app

- new Android app (separate from the events/lectures app), described as "Pharma repos", meaning pharmacy repository storage (stock/inventory); wants help writing an AI-agent prompt to build it
- about 60 users, not simultaneous
- backend idea: the app itself acts as the server, or Telegram storage via a bot
- no camera; Arabic; light and dark themes; direct APK distribution
- one pharmacy with 2-5 sections; purpose is showing which meds are available in each section (not prescribing); data may live on the admin's device or in a Telegram group
- maybe multiple editors (not only the admin); availability display maybe exact quantities or just low/out status (undecided)
- editors update a few times a day; wants a fallback if Telegram is unavailable; noted a Telegram bot can read the group's pinned message
- fewer than 100 medications; initial list loaded manually or imported
- medication names in both Arabic and English; expiry only as an optional badge; most readers are doctors who need an encrypted connection file to access; top admin can create accounts and other admins too; admins can add and rename sections; no notifications (opening the app is enough); refresh on open plus manual refresh
- app name: عقاقير; one revocable connection file for all readers; app opens with passcode or fingerprint; exports supported; tip shown when an item is empty in one section but available in another; prices optional (outside/market prices, the pharmacy itself is free)
- wants a first-launch guide in the app: set up a new pharmacy or join an existing one via a connection file
- one phone holds only one pharmacy
- editors can update any section; admins manage categories; each medication has a free-text note field
- recovery if top admin loses phone: second admins and backups; no auto-lock, app lock (passcode/fingerprint) is optional; screenshots allowed; connection file expires after 30 days; doesn't care about APK hosting; no color/design preference (agent decides)

## Design direction

- Has an Android project called Aqaqeer (Aqaqeer-Final); asked for a design critique of it (Nov 2026).
- Feels the current UI is "numb" (lifeless/dull).
- Scientific names are the priority in the UI.
- Aqaqeer is a small-scale one-hospital app, 100 users max; asked for a logic review (no complete new features needed), then follow-up "more items" rounds
- wants it easy, not complicated

[Library index](../../README.md)
