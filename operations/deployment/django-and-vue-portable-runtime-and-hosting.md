---
title: Django and Vue - Portable Runtime and Hosting
---

# Django and Vue - Portable Runtime and Hosting

[Backend index](../../backend/README.md) · [Android network connections](../../android/devices-and-ui/device-diagnostics-and-network-connections.md)

Keep environment selection, application startup, schema setup, dependency installation, frontend builds, service activation and public deployment separate. A helper named “start” can perform setup/seeding, while another only launches existing state. Read its current implementation before using it for diagnostics.

## Reproduce the intended environment

Use the project's compatible interpreter, declared package manager and pinned requirements/lock. A Linux/Python version snapshot is not a cross-platform lock or proof of clean installation elsewhere. If binary-only installation is required and a wheel is missing, report the exact artifact rather than silently enabling compilation or changing pins.

Run the chosen environment's executable explicitly. A copied virtual environment may contain machine-specific interpreter paths/native binaries; recreate it on the target platform from reviewed requirements. A browser-compatible frontend does not establish native Windows backend support: Clinic documents a Windows/Linux Waitress runtime; Mukhtabir documents Linux production/WSL rather than native Windows production. Preserve those distinct support boundaries.

Copy example config only if the private destination is absent. Preserve existing secret keys, backup keys and unrelated values. Establish the actual precedence of exported environment, selected settings, dotenv file and command-line options. Restart processes after environment changes; changing database selection neither transfers records nor initializes schema.

## Separate backend profiles and state

A portable SQLite mode may isolate database, media, uploads, exports, backups, cache and cookie names together. Selecting just a different database filename does not automatically isolate the rest. An empty new root is a fresh instance, not a copy. Stop writers and preserve the complete runtime when relocating data.

External database profiles need the actual server, matching driver, credentials/port, engine-specific options and an appropriate shared cache. Accepting a backend module name is not proof that provisioning, native backup/restore, locking or administrative commands support that engine. PostgreSQL TLS settings are independent of browser/Android TLS.

Keep runtime paths and private storage out of public aliases. Do not invoke a bootstrap, clean reset, demo seeder or schema helper to verify source or repair a missing folder. Diagnostics may access DB/cache even if they do not mutate; document their actual scope. Fresh schema and deployed readiness require their own authorized work.

## Align browser, API and mobile origins

Use a same-origin `/api/v1` browser base with a development proxy where the app supports it. Configure the real backend target and restart the dev server after changes. Different projects implement different `VITE_*` names; these values are public build configuration and must never contain credentials.

A phone browser needs the PC's LAN origin for the frontend, while a proxy on that PC can still reach the backend via loopback. `0.0.0.0` is a bind address; phone localhost is the phone. Choose explicit distinct ports for parallel instances and trust the corresponding exact browser origins. Identify a port's owner before stopping anything; do not terminate an unrelated server to free the port.

HTTP development must use its intended cookie/security overlay. Secure cookies will not behave like ordinary cookies on an arbitrary plain-HTTP LAN origin. Keep hostnames, scheme, external port, credentialed CORS, CSRF trusted origins, session/CSRF bootstrap and the selected API prefix consistent. Do not fix a permission failure by disabling CSRF.

## Reverse proxy and SPA routing

TLS terminates at the HTTPS proxy; upstream WSGI can bind loopback or an intended protected socket. Do not expose development servers, database/cache ports or private runtime directories publicly. A WSGI server choice/worker count is not measured capacity.

Forward the actual public host **including its port when relevant**, and a proxy-controlled scheme. Trust forwarded IP/scheme headers only from the configured proxy path; strip/replace client-supplied values at that boundary. A naive forwarded address must not bypass an admin IP rule.

Serve public collected static assets deliberately. Keep protected media/documents behind current API authorization in both debug and production. API/admin/static routing precedes a history fallback: an unknown API URL must remain an API 404, never an HTML SPA success. A Vite development proxy or preview server is not production routing.

For a backend-served SPA, an approved frontend build must exist before collecting its assets. Keep fonts that the PDF renderer finds outside the compiled output. Public asset permissions must not be applied recursively to project roots, runtime files or private secrets.

## Shared hosting and cPanel

Verify the provider's actual Python/Passenger application facility, interpreter versions, terminal/dependency access, database engines/drivers, native libraries, process limits and background-job support. CloudLinux's “Setup Python App” is one interface, not a universal requirement for all cPanel WSGI hosting; cPanel also documents Application Manager. MariaDB/PostgreSQL availability and network-filesystem SQLite suitability depend on the host.

Keep the application root/private environment outside the public frontend document root. Configure the host's WSGI entry to import the actual Django settings/application using the selected virtual environment; preserve provider-generated interpreter setup where required. Store production secrets privately and retain the application's declared pins rather than blindly upgrading pip or framework versions.

For a static Vue SPA, upload an already approved build with its correct base path. A browser-only SPA needs no running Node process; SSR/server-side features do. Put the index at the intended document root/subpath and configure history fallback only after excluding API/static/media and real files/directories. Cross-subdomain cookie authentication needs explicit CORS **and** CSRF/cookie configuration. Use private error logs for 500/503 diagnosis; do not expose public DEBUG tracebacks. Restart through the provider's actual Passenger mechanism after source/environment changes.

Recovered source: Joplin `aedcda6922024f998a8ace4e05110959.md`. [cPanel WSGI documentation](https://docs.cpanel.net/knowledge-base/web-services/how-to-install-a-python-wsgi-application/).

## Service dependencies

Pango/Fontconfig/font files and libmagic may be required alongside Python packages. On Windows match native/Python bitness and deliberate DLL directories; keep the MIME database and required fonts accessible to the **service** account. On Linux use package names for the actual distro release. Native dependency availability and OS marker resolution are separate from verified runtime execution.

Configure service/timer/Task Scheduler executable, working directory, production settings, environment, restart/non-overlap policy and writable paths explicitly. User services may not inherit terminal PATH. A configured cross-platform server does not automatically launch background jobs.

## Prepare, review, activate

A configuration generator can prepare Nginx/systemd/cron/certificate/env fragments without installing or starting them. Refuse unintended overwrites, preserve old reviewed outputs, and merge non-secret fragments into private config carefully. A syntax check is not service activation, public reachability or successful login.

Resolve existing port/site conflicts before installation; preserve SSH/admin access during firewall/router changes. Expose only intended public listeners. Static-IP certificates need an IP SAN and a deliberate trust/renewal plan; public certificate distribution never includes the private key. Separate certificate rotation, Android trust rollout, SMTP/FCM credentials and production signing.

Before updating, record last-good source/config, make a verified backup, stop/drain relevant writers, apply only authorized dependency/schema/assets changes, validate configuration, then deliberately restart and check health/login/writes/protected downloads. A rollback may need a compatible data recovery plan; old source alone is not always sufficient.

## Diagnostic layers

Differentiate interpreter/import/native-library failure, DNS/route/bind/port failure, certificate/hostname failure, reverse-proxy scheme/origin failure, authentication/authorization/CSRF, schema/cache readiness and application errors. TCP keepalive can help release dead paths but does not repair a connection, impose a business deadline, or justify replaying failed writes. A single sanitized socket event should not hide unrelated application exceptions.

Deployment, actual proxy parsing, Windows execution, public HTTPS, browser rendering, SMTP/FCM delivery, physical printing and runtime concurrency remain independent evidence categories. [Django deployment checklist](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/), [source coverage](../../library/guide-sources-and-checks.md#historical-project-extraction).
