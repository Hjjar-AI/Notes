# Web Server and Android

Original passages from the 30 November 2026 memory exports, grouped by subject. Expand a source to see its original text and metadata.

<details>
<summary>Web server android app · Export 2</summary>

Source file `02-projects-documents-and-study/areas/web-server-android-app.md`.

````markdown
---
name: "web-server-android-app"
description: "Project to build a web server + Android app via an AI agent; drafting the agent prompt, with decisions so far (audience, Android stack)"
---

- wants help writing a prompt for an AI agent to build a web server + Android application
- intended users: the public
- Android approach: Kotlin + Jetpack Compose
- backend stack: not decided yet
- login: email + password; Android offline: only cache some data; server hosting: own computer for now
- database: not decided yet; device features wanted: push notifications, camera/image upload, location/maps; wants the agent to plan first and wait for approval before building
- app is free (no monetization); expects dozens of users in year one; content (services and lectures) is visible to others, with reporting and moderation
- roles: users + moderators + admin; wants email verification + password reset; photos used for profile pictures and service listings (no posts)
- images stored on server disk; map provider: OpenStreetMap; location used to define the place of a service center or lecture
- push triggers: moderator action on own content, reminder before an event (no nearby-location notifications); languages: Arabic main, maybe English; agent: Claude Code / Codex
- content visibility/permissions: to be defined later; offline cache: lists/recent posts and the user's own data; coding experience: beginner (wants lots of explanation)
- moderators/admins work in both a web dashboard and the Android app; photos compressed to ~1 MB; public access to home server planned via IP address + HTTP or self-signed certs
- chose to keep IP + self-signed certs for server access; users can delete their account and data (in app and on server); report reasons: spam, wrong/fake info, other (free text)
- backups: automatic weekly; testing: core logic + each endpoint; server packaging: plain run scripts
- content types: only events/lectures with date and place and service center listings (no posts); moderation workflow: not decided yet; app theme: light and dark
- moderators can edit/delete events and listings (organizers can also cancel and reschedule their own events, moderators get notified); search: by text and filter by date/category; wanted a few more questions before the final prompt
- app purpose: a focal service point plus lecture announcements and reminders app, aimed at psychiatrists and maybe psychologists; only approved organizers can create events/listings; reminder timing chosen by each user
- distribution: direct APK download; minimum Android version: leave to the agent to decide with reasons (earlier said maybe Android 6); organizer approval: user requests, moderator approves
- wants a terms + privacy consent screen on signup
- no phone GPS (users pick places on the map manually); event fields: title, date, time, place, description, speaker name, topic, registration link/contact, PDF attachments; service point fields: name, address, phone, working hours, specialty/category, contact person, photos, maybe approximate price options
- PDF attachment limit: 5 MB; past events move to an archived section loaded on demand (lazily); no comments feature
- no posts feature at all, only services and lectures; users set reminders on events (no separate saved-events screen)
- lectures can be in-person or online (with a link); events can recur (weekly/monthly series); users can add events to phone calendar and share them
- sharing sends both text (title/date/place) and a deep link into the app; categories cover both specialties and event topics; home screen shows a list of upcoming events
- shared link without the app installed shows a simple web page with event details + APK download link; services list needs advanced sorting
- services list sort/filter: name A-Z, specialty/category, approximate price, open now (working hours); search handles Arabic and English with spelling variants; wants a map screen showing all service points
- map clusters nearby markers; working hours entered per day with multiple time ranges; approximate prices as numbers with currency
- organizer picks the currency per listing; no 2FA; login sessions stay active for weeks
- email sending provider: not sure yet; wants a Settings screen with a toggle per notification type; color direction: "all" (blue/teal, green, and neutral were the options offered)
- colors: one default theme now, other color themes as options later; wants a short onboarding intro on first launch; browse-before-login to be decided later (configurable)
- server should auto-start on boot; home IP is already static; logging: simple daily log files
- server computer runs Linux; wants Git with a commit after each milestone
- weekly backups stored on the same computer in a different folder; audit log of moderator/admin actions: not sure; wants basic admin stats (users, events, reports) in the dashboard
- new events/listings need moderator approval before appearing; minimum password length 6 characters; temporary lockout after repeated failed logins
- organizers can mark an event cancelled and users with reminders get notified; app language follows the phone's language, default Arabic; wants a simple feedback/contact form to admins
- wants a privacy screen listing the app's data policy plus a delete-account button
- digits follow the phone's setting; calendar (Gregorian/Hijri) chosen by the user in Settings; PDF attachments are downloaded and opened with another app
- organizers get a public profile page (name, bio, their events); up to 5 photos per service listing; the app handles event registration itself with a seat limit and a registered list
- when an event is full: automatic waitlist; users can cancel registration until a set time before the event; organizers can see names and emails of registrants
- organizers can edit other fields of their own events/listings but those changes need moderator approval; admin-only powers: roles, ban/delete users, stats, audit log (moderators lack these); moderators/admins must also hold the organizer role to create events/listings
- moderator rejection reason is optional; banned users see a message with the reason and can't log in; organizer request form asks for name, workplace, short reason, plus a credential/license document upload
- credential documents: deleted after the moderator's decision, photo or PDF, max 5 MB
- credentials folder excluded from backups; moderators can dismiss a report, hide the item, or warn the organizer; reporters get no outcome feedback
- event time entered as start time + duration; multi-day events allowed (start and end dates); time zone handling: not sure (agent to propose)
- time zone approach: agent proposes (my suggested default was UTC storage + per-event zone); multi-day events show the date range in lists; one registration per user per event
- organizers cannot message registrants (automatic notifications only); optional quiet night period where notifications still arrive but silently, disabled by default; organizers see registered/waitlist counts and can export registrations
- registration export in CSV and PDF; user sets own quiet-hours start and end time; organizers see and export registrants in both the dashboard and the app
- organizers create/edit events and listings in both the app and the dashboard; organizers see views and registration counts per event; has an app name already (will tell me)
- web dashboard in Arabic and English; event view counting: agent proposes; app icon/logo: later
- lists refresh by pull-to-refresh plus automatic refresh on open; offline/unreachable server shows a clear banner with a retry button; wants a short in-app guide for organizers
- anyone can register an account; "service point" covers all kinds (clinic/center, contact person/office, service at a place); events and service points are linked in different ways
- service point/event link design: agent proposes (my suggestion: service point has a type, events optionally link to one as venue, service point page lists its events); phone numbers and contact person names visible only to logged-in users; verified badge shown on approved organizers
- app covers several countries (international); guests can browse events and services but contact details and registration need login; categories are managed by moderators and admins
- users filter events/services by country and city; languages are Arabic + English only; event times shown in both the event's time zone and the user's local time
- country/city entry method: agent proposes; phone numbers entered with country code and validated; any moderator can handle any item (no regional assignment)
- first admin account creation: agent proposes; fake-account limiting: email verification + rate limits only (no CAPTCHA); keep the last 4 weekly backups
- notification permission asked when the user first sets a reminder or registers; in-app notification list: not sure; notification text in the user's app language
- verification/reset emails in Arabic and English together; Settings has 'Forgot password' and 'Change email'
- wants a "My registrations" screen for users (registered events and waitlist status) and a "My items" screen for organizers showing each item's approval status (pending/approved/rejected)
- events can have up to 3 images; service point page quick actions: call, open directions in a maps app, share, copy address; registration confirmed in-app only
- agent drafts placeholder Terms and Privacy Policy text that can be edited; admin editing of those texts without an app update: not sure; admins can broadcast announcements to all users
- announcements delivered as push notification plus in-app banner; audience targeting should be optional and "smart"; users can turn announcements off in Settings
- announcement targeting: everyone (default), organizers only, or filtered by country/city; users can follow organizers and categories and get notified of new events; dashboard admin pages reachable from the internet like the rest of the server
- no 2FA, passwords only (including admins); follow notification frequency (instant vs daily digest) chosen by the user in Settings; each category has a public page
- users can download a copy of their own data; accessibility: basic support only; users can log out of all devices
- waitlist: first person is automatically registered when a seat opens, with a notification; recurring events allow registration both per occurrence and for the whole series; if an organizer's role is removed or account deleted, their items stay published, owned by the user
- when an organizer deletes their account, what happens to their published items: agent proposes; lowering the seat limit below current registrations is blocked until the organizer removes registrations; organizers can set an optional registration deadline
- registration cancellation cutoff is set per event by the organizer; rejected items can be edited and resubmitted; reports never auto-hide items, moderators decide
- overlapping registrations: warn the user but allow; organizers can duplicate an existing event as a template; after a reschedule, registered users must re-confirm
- re-confirm after reschedule: allowed until a set time before the event; users who don't re-confirm are cancelled and the seat goes to the waitlist; the seat stays reserved during the re-confirm window
- the per-event cancellation cutoff is also the re-confirm deadline; if an organizer reschedules when the cutoff has passed or is close, still allow it with a minimum re-confirm time (e.g., 12 hours); people already on the waitlist stay on it automatically after a reschedule
- deleted items are soft-deleted for 3 days then hard-deleted; deleting an event with registrations notifies registered users and cancels their registrations; warn if a very similar service point already exists (duplicate check)
- moderators and admins can restore an item during the 3-day window; duplicate service point detection is by similar name only; the organizer can proceed after seeing the warning and the moderator sees a flag
- an event becomes "past" and moves to the archive at midnight after it ends; only moderators/admins can add past-dated events; after a rejected organizer request the user can reapply immediately
- moderators/admins adding past events also need the organizer role (no exception); organizer requests limited to one open request at a time; search can include the archive via a filter
- banned users keep their registrations and items, login is just blocked; a pending item is locked while one moderator reviews it; users with an unverified email can browse but not register or request organizer status
- push notifications to banned users stop entirely; moderators manage a banned organizer's events; a review lock lasts until the moderator finishes or an admin unlocks it
- accounts that never verify their email are deleted after 7 days; handling of failed push notifications: agent proposes; admins limited to a few announcements per day
````

</details>
