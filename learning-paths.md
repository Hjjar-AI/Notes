# Learning paths

Ordered reading lists for common goals. Follow a path top to bottom, and stop when you have what you need. The [main index](README.md) is better for lookups; paths are for learning a subject in sequence. The older [learning roadmaps](Learning/Roadmaps.md) hold saved study plans.

- [From Git basics to CI](#from-git-basics-to-ci)
- [From a Python script to a hosted web app](#from-a-python-script-to-a-hosted-web-app)
- [Run and look after a Linux server](#run-and-look-after-a-linux-server)
- [Understand and fix networks](#understand-and-fix-networks)
- [Build and release an Android app](#build-and-release-an-android-app)
- [Build and deploy a Vue front end](#build-and-deploy-a-vue-front-end)
- [Set up a productive editor](#set-up-a-productive-editor)

## From Git basics to CI

1. [Daily Git work and recovery](Git/daily-work-and-recovery.md): the working model, commits, sync.
2. [Git cheat sheet](Git/git-cheat-sheet.md): keep it open while you practice.
3. [Branches and conflicts](Git/branches-and-conflicts.md): merge, rebase, resolve.
4. [Commit messages and pull requests](Git/commit-messages-and-pull-requests.md): collaboration habits.
5. [Git troubleshooting playbook](Git/git-troubleshooting-playbook.md): read it once before you need it.
6. [Repository hygiene](Git/repository-hygiene.md): ignores, line endings, hooks.
7. [GitHub repository controls](Git/github-repository-and-ci.md): protected branches and reviews.
8. [GitHub Actions cheat sheet](Git/Workflows/github-actions-cheat-sheet.md), then [builds, artifacts and releases](Git/Workflows/GitHub%20Actions%20-%20Builds,%20Artifacts%20and%20Releases.md).
9. [New project repository checklist](Git/new-project-repository-checklist.md): put it all together.

Goal check: you can open a pull request that triggers a passing workflow on a protected branch.

## From a Python script to a hosted web app

1. [Python packaging and tooling](Software%20Design/References/python-packaging-and-tooling.md): environments, locking, building.
2. [Python environments and testing in VS Code](IDE/python-environments-and-testing-in-vscode.md).
3. [Testing Django and Flask with pytest](Backend/testing-django-and-flask-with-pytest.md).
4. [Self-hosting a Flask web app](Backend/Flask/Self-Hosting%20a%20Flask%20Web%20App.md) or [Django web server and complex logic](Backend/Django%20-%20Web%20Server%20and%20Complex%20Logic.md).
5. [Database choice for Django](Backend/Databases/Database%20Choice%20for%20Django.md), then [PostgreSQL setup and restore](Operations/postgresql.md).
6. [HTTP API design checklist](Backend/APIs/http-api-design-checklist.md) if clients will call it.
7. [Host and update a web app](Operations/hosting.md), with [systemd](Systems/Linux/systemd-services-and-timers.md) or [Docker and Compose](Operations/docker-and-compose-essentials.md).
8. [Nginx reverse proxy](Operations/Nginx/Nginx%20Reverse%20Proxy%20-%20Practical%20Guide.md) and [web security](Backend/Security/Web%20Security%20-%20Django%20Hosts%2C%20CSRF%2C%20and%20SPA%20Cookies.md).
9. [Secrets management](Operations/secrets-management.md), [logging and monitoring](Operations/logging-and-monitoring-basics.md), [backups and restore](Operations/backup-strategy-and-restore.md).

Goal check: the app runs as a service behind HTTPS, logs rotate, and you have restored a backup once.

## Run and look after a Linux server

1. [Linux command line cheat sheet](Systems/Linux/linux-command-line-cheat-sheet.md).
2. [SSH on Ubuntu](Systems/Linux/SSH%20on%20Ubuntu.md).
3. [Firewall basics with ufw](Systems/Linux/firewall-basics-with-ufw.md).
4. [systemd services and timers](Systems/Linux/systemd-services-and-timers.md).
5. [New Linux server checklist](Operations/new-linux-server-checklist.md) as the build order.
6. [Server hardening checklist](Operations/server-hardening-checklist.md).
7. [Logging and monitoring basics](Operations/logging-and-monitoring-basics.md).
8. [Backup strategy and restore rehearsal](Operations/backup-strategy-and-restore.md).
9. [Multiple Linux accounts](Systems/Shared%20Administration/Multiple%20Linux%20Accounts.md) when several people share a machine.

Goal check: you can rebuild the server from your notes and prove it with a restore.

## Understand and fix networks

1. [Networking fundamentals](Networking/Routing%20and%20Addressing/Networking%20Fundamentals.md).
2. [Subnetting](Networking/Routing%20and%20Addressing/Subnetting.md) and [routing tables](Networking/Routing%20and%20Addressing/Routing%20Tables.md).
3. [Network troubleshooting toolkit](Networking/network-troubleshooting-toolkit.md).
4. [DNS basics and troubleshooting](Networking/dns-basics-and-troubleshooting.md).
5. [LAN setup and DHCP](Networking/Home%20Routers/LAN%20Setup%20and%20DHCP.md), [router port forwarding](Networking/Home%20Routers/Router%20Port%20Forwarding.md), [guest networks](Networking/Home%20Routers/Guest%20Networks.md).
6. [VLANs and PVIDs](Networking/Routing%20and%20Addressing/VLANs%20and%20PVIDs.md), [access control lists](Networking/Home%20Routers/Access%20Control%20Lists.md).
7. [Virtual hosts](Networking/Virtual%20Hosts.md) and [6RD and IPv6](Networking/Routing%20and%20Addressing/6RD%20and%20IPv6.md) for specialized setups.

Goal check: given a failure, you can say which layer broke and prove it with one command.

## Build and release an Android app

1. [Java setup for Android projects on Linux](Android/Java%20Setup%20for%20Android%20Projects%20on%20Linux.md).
2. [Android toolchains and shared SDKs](Android/Android%20Toolchains%20-%20Shared%20SDKs%20and%20Gradle%20Caches.md).
3. [ADB and Gradle cheat sheet](Android/adb-and-gradle-cheat-sheet.md).
4. [Install on a device](Android/Install%20on%20a%20Device.md) and [device diagnostics](Android/Device%20Diagnostics%20and%20Network%20Connections.md).
5. [Build and cache troubleshooting](Android/build-cache-troubleshooting.md).
6. [Android compatibility](Android/Compatibility/README.md) and [native UI and device checks](Android/native-ui-and-device-checks.md).
7. [Signing keys and GitHub secrets](Android/Android%20Signing%20Keys%20and%20GitHub%20Secrets.md).
8. [Release automation reference](Android/Release%20Automation%20Reference.md) and the [Android workflow kit](Git/Workflows/Android/README.md).

Goal check: a tagged commit produces a signed artifact you have installed as an update on a real device.

## Build and deploy a Vue front end

1. [Node and frontend tooling](Design%20and%20Documents/Frontend/node-and-frontend-tooling.md).
2. [Vue 3 setup and core dependencies](Design%20and%20Documents/Frontend/Vue/Vue%203%20-%20Setup%20and%20Core%20Dependencies.md).
3. [Vue SPA design and delivery](Design%20and%20Documents/Frontend/Vue/Vue%20SPA%20-%20Design%20and%20Delivery.md).
4. [UI ownership, themes and RTL](Design%20and%20Documents/Frontend/UI%20Ownership%20Themes%20and%20RTL.md).
5. [Real-time features across Django, Vue and Android](Backend/APIs/Real-Time%20Django%20Vue%20and%20Android.md) if you need live updates.
6. [Vue 3 building and deploying a site](Design%20and%20Documents/Frontend/Vue/Vue%203%20-%20Building%20and%20Deploying%20a%20Site.md), then [Django and Vue hosting](Operations/Deployment%20Notes/Django%20and%20Vue%20-%20Portable%20Runtime%20and%20Hosting.md).

Goal check: a production build served by Nginx handles a page refresh on a client-side route.

## Set up a productive editor

1. [VS Code shortcuts and productivity](IDE/vscode-shortcuts-and-productivity.md).
2. [VS Code settings, tasks and launch](IDE/vscode-settings-tasks-and-launch.md).
3. [Git in VS Code](IDE/git-in-vscode.md).
4. [Python environments and testing in VS Code](IDE/python-environments-and-testing-in-vscode.md).
5. [Dev Containers and remote development](IDE/dev-containers-and-remote-development.md).

[Symptom index](symptom-index.md) · [Glossary](glossary.md) · [Cheat sheets](cheat-sheets.md)
