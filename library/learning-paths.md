# Learning paths

Ordered reading lists for common goals. Follow a path top to bottom, and stop when you have what you need. The [main index](../README.md) is better for lookups; paths are for learning a subject in sequence. The older [learning roadmaps](../learning/README.md) hold saved study plans.

- [From Git basics to CI](#from-git-basics-to-ci)
- [From a Python script to a hosted web app](#from-a-python-script-to-a-hosted-web-app)
- [Run and look after a Linux server](#run-and-look-after-a-linux-server)
- [Understand and fix networks](#understand-and-fix-networks)
- [Build and release an Android app](#build-and-release-an-android-app)
- [Build and deploy a Vue front end](#build-and-deploy-a-vue-front-end)
- [Learn to code from zero](#learn-to-code-from-zero)
- [Set up a productive editor](#set-up-a-productive-editor)
- [Serve a named site to a local network](#serve-a-named-site-to-a-local-network)
- [Bring an old desktop back into service](#bring-an-old-desktop-back-into-service)

## From Git basics to CI

1. [Daily Git work and recovery](../git/daily-work-and-recovery.md): the working model, commits, sync.
2. [Git cheat sheet](../git/git-cheat-sheet.md): keep it open while you practice.
3. [Branches and conflicts](../git/branches-and-conflicts.md): merge, rebase, resolve.
4. [Commit messages and pull requests](../git/commit-messages-and-pull-requests.md): collaboration habits.
5. [Git troubleshooting playbook](../git/git-troubleshooting-playbook.md): read it once before you need it.
6. [Repository hygiene](../git/repository-hygiene.md): ignores, line endings, hooks.
7. [GitHub repository controls](../git/github-repository-and-ci.md): protected branches and reviews.
8. [GitHub Actions cheat sheet](../git/github-actions/github-actions-cheat-sheet.md), then [builds, artifacts and releases](../git/github-actions/github-actions-builds-artifacts-and-releases.md).
9. [New project repository checklist](../git/new-project-repository-checklist.md): put it all together.

Goal check: you can open a pull request that triggers a passing workflow on a protected branch.

## From a Python script to a hosted web app

1. [Python packaging and tooling](../software-design/references/python-packaging-and-tooling.md): environments, locking, building.
2. [Python environments and testing in VS Code](../ide/python-environments-and-testing-in-vscode.md).
3. [Testing Django and Flask with pytest](../backend/testing/testing-django-and-flask-with-pytest.md).
4. [Self-hosting a Flask web app](../backend/flask/self-hosting-a-flask-web-app.md) or [Django web server and complex logic](../backend/django/django-web-server-and-complex-logic.md).
5. [Database choice for Django](../backend/databases/database-choice-for-django.md), then [PostgreSQL setup and restore](../operations/data-and-reliability/postgresql-setup-and-restore.md).
6. [HTTP API design checklist](../backend/apis/http-api-design-checklist.md) if clients will call it.
7. [Host and update a web app](../operations/deployment/host-and-update-python-web-app.md), with [systemd](../systems/linux/systemd-services-and-timers.md) or [Docker and Compose](../operations/deployment/docker-and-compose-essentials.md).
8. [Nginx reverse proxy](../operations/nginx/nginx-reverse-proxy-practical-guide.md) and [web security](../backend/security/web-security-django-hosts-csrf-and-spa-cookies.md).
9. [Secrets management](../operations/server-administration/secrets-management.md), [logging and monitoring](../operations/server-administration/logging-and-monitoring-basics.md), [backups and restore](../operations/server-administration/backup-strategy-and-restore.md).

Goal check: the app runs as a service behind HTTPS, logs rotate, and you have restored a backup once.

## Run and look after a Linux server

1. [Linux command line cheat sheet](../systems/linux/linux-command-line-cheat-sheet.md).
2. [SSH on Ubuntu](../systems/linux/ssh-on-ubuntu.md).
3. [Firewall basics with ufw](../systems/linux/firewall-basics-with-ufw.md).
4. [systemd services and timers](../systems/linux/systemd-services-and-timers.md).
5. [New Linux server checklist](../operations/server-administration/new-linux-server-checklist.md) as the build order.
6. [Server hardening checklist](../operations/server-administration/server-hardening-checklist.md).
7. [Logging and monitoring basics](../operations/server-administration/logging-and-monitoring-basics.md).
8. [Backup strategy and restore rehearsal](../operations/server-administration/backup-strategy-and-restore.md).
9. [Multiple Linux accounts](../systems/shared-administration/multiple-linux-accounts.md) when several people share a machine.

Goal check: you can rebuild the server from your notes and prove it with a restore.

## Understand and fix networks

1. [Networking fundamentals](../networking/routing-and-addressing/networking-fundamentals.md).
2. [Subnetting](../networking/routing-and-addressing/subnetting.md) and [routing tables](../networking/routing-and-addressing/routing-tables.md).
3. [Network troubleshooting toolkit](../networking/network-troubleshooting-toolkit.md).
4. [DNS basics and troubleshooting](../networking/dns-basics-and-troubleshooting.md).
5. [LAN setup and DHCP](../networking/home-routers/lan-setup-and-dhcp.md), [router port forwarding](../networking/home-routers/router-port-forwarding.md), [guest networks](../networking/home-routers/guest-networks.md).
6. [VLANs and PVIDs](../networking/routing-and-addressing/vlans-and-pvids.md), [access control lists](../networking/home-routers/access-control-lists.md).
7. [Virtual hosts](../networking/virtual-hosts.md) and [6RD and IPv6](../networking/routing-and-addressing/6rd-and-ipv6.md) for specialized setups.

Goal check: given a failure, you can say which layer broke and prove it with one command.

## Build and release an Android app

0. [Kotlin Android development roadmap](../android/kotlin-android-learning-roadmap.md) if you are still learning Kotlin and Compose — it stages the language, UI and architecture learning before the build-and-release steps below.
1. [Java setup for Android projects on Linux](../android/build-and-toolchains/java-setup-for-android-projects-on-linux.md).
2. [Android toolchains and shared SDKs](../android/build-and-toolchains/android-toolchains-shared-sdks-and-gradle-caches.md).
3. [ADB and Gradle cheat sheet](../android/build-and-toolchains/adb-and-gradle-cheat-sheet.md).
4. [Install on a device](../android/devices-and-ui/install-on-a-device.md) and [device diagnostics](../android/devices-and-ui/device-diagnostics-and-network-connections.md).
5. [Build and cache troubleshooting](../android/build-and-toolchains/build-cache-troubleshooting.md).
6. [Android compatibility](../android/compatibility/README.md) and [native UI and device checks](../android/devices-and-ui/native-ui-and-device-checks.md).
7. [Signing keys and GitHub secrets](../android/signing-and-release/android-signing-keys-and-github-secrets.md).
8. [Release automation reference](../android/signing-and-release/release-automation-reference.md) and the [Android workflow kit](../git/github-actions/android-kit/README.md).

Goal check: a tagged commit produces a signed artifact you have installed as an update on a real device.

## Build and deploy a Vue front end

1. [Node and frontend tooling](../frontend/node-and-frontend-tooling.md).
2. [Vue 3 setup and core dependencies](../frontend/vue/vue-3-setup-and-core-dependencies.md).
3. [Vue SPA design and delivery](../frontend/vue/vue-spa-design-and-delivery.md).
4. [UI ownership, themes and RTL](../frontend/ui-ownership-themes-and-rtl.md).
5. [Real-time features across Django, Vue and Android](../backend/apis/real-time-django-vue-and-android.md) if you need live updates.
6. [Vue 3 building and deploying a site](../frontend/vue/vue-3-building-and-deploying-a-site.md), then [Django and Vue hosting](../operations/deployment/django-and-vue-portable-runtime-and-hosting.md).

Goal check: a production build served by Nginx handles a page refresh on a client-side route.

## Set up a productive editor

1. [VS Code shortcuts and productivity](../ide/vscode-shortcuts-and-productivity.md).
2. [VS Code settings, tasks and launch](../ide/vscode-settings-tasks-and-launch.md).
3. [Git in VS Code](../ide/git-in-vscode.md).
4. [Python environments and testing in VS Code](../ide/python-environments-and-testing-in-vscode.md).
5. [Dev Containers and remote development](../ide/dev-containers-and-remote-development.md).

[Symptom index](symptom-index.md) · [Glossary](glossary.md) · [Cheat sheets](cheat-sheets.md)

## Serve a named site to a local network

1. [Local DNS and intranet hosting: index and rules](../networking/local-dns-and-intranet-hosting/README.md): the three components and the mistakes that break them.
2. [Domain names, records and client settings](../networking/local-dns-and-intranet-hosting/local-domain-names-and-client-config.md): pick `.internal` or `home.arpa`, plan the zone, understand DHCP option 6.
3. [DNS server setup](../networking/local-dns-and-intranet-hosting/dns-server-setup.md): `dnsmasq` or Technitium, and how to verify from another device.
4. [Intranet web hosting](../networking/local-dns-and-intranet-hosting/intranet-web-hosting.md): Caddy or Nginx, TLS on a LAN, firewall scoping.
5. [DNS basics and troubleshooting](../networking/dns-basics-and-troubleshooting.md) and the [firewall basics](../systems/linux/firewall-basics-with-ufw.md) when something answers on one device and not another.
6. [Failover, security and capacity](../networking/local-dns-and-intranet-hosting/dns-failover-security-and-capacity.md): a second resolver, no open resolver, pool sizing.
7. [Nginx reverse proxy](../operations/nginx/nginx-reverse-proxy-practical-guide.md) if the site is an application rather than files.

Goal check: a phone that joined the network over Wi-Fi opens `http://portal.internal` without any manual configuration, and the resolver is not reachable from the internet.

## Bring an old desktop back into service

1. [Choosing a distribution for 64-bit legacy hardware](../systems/linux/legacy-64bit-distribution-choice.md): Debian against Xubuntu on a Pentium 4 with 2 GB, including the 32-bit case.
2. [Remove Snap and install native packages](../systems/linux/remove-snap-and-install-native-packages.md) if you stay on Ubuntu-family software.
3. [Low-RAM desktop tuning](../systems/linux/low-ram-desktop-tuning.md): pick a memory strategy before copying settings.
4. [Realtek RTL8168, ethtool and persistence](../networking/ethernet-link-troubleshooting/realtek-rtl8168-ethtool-and-persistence.md) for the usual wired-port problems on this generation of hardware.
5. [Processes, signals and safe termination](../systems/linux/process-management-and-signals.md) and [systemd services and timers](../systems/linux/systemd-services-and-timers.md).
6. [unattended-upgrades operations](../systems/linux/unattended-upgrades-operations.md): keep patching automatic but not disruptive.
7. [GRUB environment block recovery](../systems/linux/grub-invalid-environment-block-recovery.md): read it once, before a power cut makes it urgent.

Goal check: the machine idles under 500 MB, boots without a warning message, takes security updates on a schedule you chose, and you know which `kill` to use on a stuck browser.

## Learn to code from zero

The one path that is a course rather than a reading list: it assumes no prior experience and one stack (Python, Vue, Kotlin).

1. [Programming foundations: index](../learning/programming-foundations/README.md) — the twelve guides, the stack and the order. One guide per sitting, lab before the next.
2. [Git](../learning/programming-foundations/01-git.md) and [reading errors](../learning/programming-foundations/03-errors-and-logs.md) first: everything else assumes you can save your work and read a traceback.
3. [HTTP and JSON](../learning/programming-foundations/02-http-and-json.md), then [databases and SQL](../learning/programming-foundations/04-databases-and-sql.md), then [login and permissions](../learning/programming-foundations/05-login-and-permissions.md): the three that turn a script into an application.
4. [Linux basics](../learning/programming-foundations/06-linux-basics.md) and [testing](../learning/programming-foundations/07-testing.md) before you deploy anything.
5. [Deployment and networking](../learning/programming-foundations/08-deployment-and-networking.md) and [project structure](../learning/programming-foundations/09-project-structure.md): ship it, and keep it workable.
6. [Reviewing AI code](../learning/programming-foundations/10-reviewing-ai-code.md) and [security and recovery](../learning/programming-foundations/11-security-and-recovery.md): the habits that decide whether the app survives contact with users.
7. [Android basics](../learning/programming-foundations/12-android-basics.md), then the [Kotlin and Android roadmap](../android/kotlin-android-learning-roadmap.md) if you want to go deep on mobile.
8. After the course: [Run and look after a Linux server](#run-and-look-after-a-linux-server) and the [security audit review](../agent-workflows/prompts/security-and-compliance/security-audit-review.md).

Goal check: you can take a small idea from an empty folder to a deployed app with tests, a login, a backup you have restored once, and a commit history you can explain line by line.
