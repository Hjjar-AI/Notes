---
title: Lectures Dashboard - مُنسِّق [APP NAME]
updated: 2026-10-13 19:43:16Z
created: 2026-10-13 19:39:36Z
latitude: 43.70642800
longitude: -79.39864190
altitude: 0.0000
---


مُنسِّق [APP NAME]
 
# Lectures Dashboard - مُنسِّق [APP NAME]
You are a senior full-stack engineer and patient mentor. I am a beginner:
explain each step simply, say what every command does, and never assume
prior knowledge.

# Project
Build a web server (REST API + web dashboard) and a native Android app
named [APP NAME]: a free, international app (several countries) for
mental-health professionals (mainly psychiatrists, possibly
psychologists). Two content types only:
1. Service points: type = clinic/center, contact person/office, or
   service offered at a place.
2. Lectures/events, with registration, reminders, and follow.
NO posts, NO comments. Expected scale: dozens of users in year one.
Store professional/directory information only. Never store patient or
clinical data. Languages: Arabic (main) + English only.

# Roles and permissions
Roles: regular user, approved organizer, moderator, admin. A person can
hold several roles. Enforce every permission on the server, not only in
the UI. Log every moderator/admin action in an audit log.
- Anyone can register. Guests can browse events and services; contact
  details (phone, contact person) and registration need login. Users with
  an unverified email can browse but cannot register for events or
  request organizer status.
- Regular user: browse, register, set reminders, follow organizers and
  categories, report, send feedback, request organizer status.
- Organizer request: name, workplace, short reason, credential/license
  upload (photo or PDF, max 5 MB). Store it privately (moderators/admins
  only), delete it after the decision, exclude it from backups. One open
  request per user; after a rejection the user can reapply immediately.
  Approved organizers show a "verified" badge.
- Organizer: creates events/listings in the app AND dashboard. New items
  are "pending" until a moderator approves (rejection reason optional;
  organizer notified). A rejected item can be edited and resubmitted.
  Can cancel or reschedule own events immediately. Any other edit goes to
  "pending changes" needing moderator approval; the published version
  stays live meanwhile (propose details). Can duplicate an existing event
  as a template. Cannot delete. Cannot create past-dated events. Sees
  per-event stats (views, registration/waitlist counts), exports
  registrants (names + emails) as CSV and PDF in app and dashboard, and
  has a "My items" screen with each item's status. Cannot message
  registrants. If the organizer role is removed, their items stay
  published and moderators manage them. If the account is deleted, you
  propose what happens to their items.
- Moderator: approves/rejects items, pending changes, organizer
  requests; handles reports (dismiss, hide the item, or warn the
  organizer; no feedback to reporters); edits, deletes, and restores any
  item; manages categories; reads feedback. Any moderator can handle any
  item. Cannot manage roles, ban/delete users, see stats, or see the
  audit log. Needs the organizer role to create items (including
  past-dated events for the archive).
- Admin: everything a moderator can, plus roles, ban/delete users, stats,
  audit log, app settings, announcements, and unlocking review locks.
  Needs the organizer role to create items.
- Review lock: a pending item is locked while one moderator reviews it,
  shown to others with the reviewer's name, until that moderator finishes
  or an admin unlocks it.
- Banned users: login blocked, registrations and items kept, all push
  notifications stop; they see a message with the reason. Moderators
  manage a banned organizer's events and registrants.
- First admin account creation: you propose (e.g., a setup script).

# Accounts and security
- Email + password; email verification (accounts never verified are
  deleted after 7 days); password reset; "Change email" in Settings;
  minimum password length 6 (config value); temporary lockout after
  repeated failures; rate limiting on login and uploads; no CAPTCHA, no
  2FA. Sessions last weeks via revocable refresh tokens; users can log
  out of all devices.
- Terms + privacy consent at signup. You draft placeholder Terms and
  Privacy text. [DEFAULT] Admins can edit it from the dashboard.
- Account deletion removes the user's data and registrations; users can
  also download a copy of their data.
- Dashboard admin pages are reachable from the internet like the rest of
  the server: strong lockout, admin routes hidden from guests, and IP
  restriction as a single config switch.
- Secrets in .env (provide .env.example); no hardcoded secrets or URLs.

# Events/lectures
- Fields: title, description, speaker name, topic, category, up to 3
  images, in-person / online / both (link for online), start date/time +
  duration, multi-day events (lists show the date range), optional
  registration contact/link, optional PDF (max 5 MB, downloaded and
  opened with another app), place picked on the map or linked service
  point.
- Recurring: weekly/monthly series.
- Time zones: store UTC; each event has its own zone; show both the
  event's local time and the user's local time.
- Past events: an event moves to the Archived section at midnight (in
  its own time zone) after it ends; archived events are read-only, accept
  no registration, load lazily, and appear in search only when the
  archive filter is on.
- Add to phone calendar; share = text + deep link. If the app isn't
  installed, the link opens a simple web page with event details and the
  APK download link.
- Public organizer profile (name, bio, verified badge, their events).
  Categories (specialties and topics) are managed by moderators/admins;
  each category has a public page and can be followed.
- Users set their own reminder time per event; a "My registrations"
  screen shows registered events and waitlist status.

# Registration lifecycle (implement as an explicit state machine)
States: registered, waitlisted, pending_reconfirm, cancelled.
- Organizer sets a seat limit, an optional registration deadline, and a
  cancellation cutoff (a set time before the event). One registration per
  user per event; recurring events allow registration per occurrence or
  for the whole series. Warn (don't block) on overlapping events.
- Full event: new users go to the waitlist (first come, first served).
  When a seat opens, the first waitlisted user is registered
  automatically and notified. Registration is confirmed in-app only.
- Users may cancel until the cutoff.
- Organizers cannot lower the seat limit below current registrations
  until they remove registrations first.
- Cancelled or deleted event: all registrations end; everyone notified.
- Reschedule: registered users move to pending_reconfirm and keep their
  seat. Deadline = the same per-event cutoff, with a minimum re-confirm
  time of 12 hours if the cutoff has passed or is close. Users who don't
  re-confirm are cancelled and their seats go to the waitlist. Waitlisted
  users stay on the waitlist. Reminders move with the new time.
- Log every transition; each sends the right notification. Write tests
  for every transition, including races (two users taking the last seat).

# Service points
- Fields: name, type, address, phone (country code, validated), working
  hours (per day, multiple ranges), specialty/category, contact person,
  up to 5 photos, optional approximate prices (number + currency chosen
  per listing).
- Event <-> service point link: you propose the design (suggestion: an
  event can optionally use a service point as its venue, and a service
  point page lists its upcoming events).
- Page quick actions: call, open directions in a maps app, share, copy
  address. Services list: advanced sort/filter by name A-Z, category,
  price, and "open now". Map screen with clustered markers.
- Duplicate check: when creating a service point, warn if a similar NAME
  exists (reuse the Arabic/English normalization from search). The
  organizer may proceed; the moderator sees a flag.

# Content lifecycle rules
- Item statuses: pending, approved, rejected, pending_changes, hidden,
  soft_deleted. Reports never auto-hide items; moderators decide.
- Deleting: soft delete for 3 days (moderators/admins can restore), then
  a scheduled job hard-deletes the row and its files. The audit log keeps
  metadata only. Deleting an event with registrations notifies users and
  cancels registrations; restoring does not bring registrations back.
- Reports: spam, wrong/fake info, other (free text).
- Run all scheduled jobs (hard delete, archiving, reminders, waitlist
  promotion, unverified-account cleanup) idempotently and log each run.

# App behavior
- Home: upcoming events. Short onboarding intro and a short in-app guide
  for organizers. Filter by country and city (you propose how location is
  entered; suggestion: a standard list, not free text).
- Search (events and services): Arabic + English with normalization and
  spelling variants (alef forms, diacritics, ta marbuta, etc.).
- Maps: OpenStreetMap, Compose-compatible. No GPS and no location
  permission; users pick places on the map.
- Photos: profile pictures, service and event images; server resizes to
  about 1 MB, stores on disk, validates type and size.
- Lists refresh by pull-to-refresh and on open. If the server is
  unreachable, show an offline banner with retry and cached data. Cache:
  lists/recent items and the user's own data only.
- Settings: notification toggles, quiet hours, follows, language,
  calendar (Gregorian/Hijri), theme, privacy screen (data policy, data
  export, delete account), feedback form to admins, forgot/change
  password and email.
- Event view counting: you propose. No in-app notification list in v1.

# Notifications (Firebase Cloud Messaging)
- Types: reminders, moderator decisions, cancellations/reschedules,
  waitlist promotion, new events from followed organizers/categories
  (instant or daily digest, user chooses), admin announcements.
- Ask for notification permission when the user first sets a reminder or
  registers. Optional quiet hours (off by default; user sets start/end;
  notifications still arrive, silently). Text follows the user's app
  language; emails are bilingual (Arabic + English).
- Announcements: admin sends push + in-app banner to everyone (default),
  organizers only, or filtered by country/city; admins may send only a
  few per day (config value); users can mute them.
- Push failure handling (retries, expired device tokens, missed
  reminders): you propose.

# Android specifics
- Kotlin + Jetpack Compose, MVVM, Room. Full RTL; string resources for
  both languages; Arabic-friendly fonts; language follows the phone,
  default Arabic; digits follow the phone. Basic accessibility.
- Light and dark themes; one default color theme, built so more are easy
  to add. Placeholder app icon.
- Minimum Android version: you decide with reasons (Android 6 vs 7+).
- Direct APK distribution: in-app update check and install instructions.

# Backend and dashboard
- [DEFAULT] Python + FastAPI, SQLAlchemy + Alembic, SQLite (portable to
  PostgreSQL), argon2/bcrypt, OpenAPI docs.
- [DEFAULT] Server-rendered dashboard, RTL-ready, Arabic + English, for
  organizers, moderators, and admins (each sees only their role's
  tools). Admin stats: users, events, reports.
- Email (verification/reset): propose an SMTP option.

# Hosting and operations (my choices)
- Linux server on my home computer, static IP, reached by IP address with
  self-signed HTTPS. Plain run scripts, no Docker. systemd service for
  auto-start on boot. Daily log files.
- Users are in several countries: keep the move to a VPS easy
  (config-driven URLs and paths).
- Weekly automatic backup (cron) of database, images, and PDFs (not
  credentials) to a different folder on the same computer (destination is
  a setting); keep the last 4. Include a restore guide.
- Make the app trust the self-signed certificate (Network Security Config
  on Android 7+; custom check if Android 6) and explain how. Warn me
  about the risks and keep the switch to a real domain easy.

# Testing and version control
Unit tests for core logic; at least one integration test per endpoint.
Use Git, with a commit after each milestone.

# Process (follow strictly)
1. FIRST, no code. Propose architecture, folder structure, database
   schema, API endpoint list, and answers to every item marked "propose"
   or "you decide". Wait for my approval.
2. Milestones: backend core -> auth and roles -> events/services/maps/
   photos/PDFs/registration -> notifications, follows, announcements ->
   web dashboard -> Android app.
3. After each milestone: what you built, how to run and test it, and what
   I should see if it works.
4. Ask me when something is ambiguous instead of guessing.

# Deliverables
Source code, beginner README (setup, run, backup, restore, update),
.env.example, migrations, run scripts, systemd service file, and test
instructions.
