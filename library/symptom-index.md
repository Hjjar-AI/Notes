# Symptom index

Find the message or behavior you are seeing, then follow the link. Each row names the usual cause and the guide that explains the fix. Check the exact wording of your error, since similar messages can have different causes. For Git-only problems the [Git troubleshooting playbook](../git/git-troubleshooting-playbook.md) goes into more detail.

- [Git and GitHub](#git-and-github)
- [Linux and services](#linux-and-services)
- [Windows](#windows)
- [Network and DNS](#network-and-dns)
- [Web applications and databases](#web-applications-and-databases)
- [Containers](#containers)
- [Python and Node tooling](#python-and-node-tooling)
- [Android](#android)
- [Security incidents](#security-incidents)

## Git and GitHub

| You see | Usual cause | Go to |
| --- | --- | --- |
| `rejected ... non-fast-forward`, `fetch first` | The remote has commits you lack | [Push rejected](../git/git-troubleshooting-playbook.md#push-rejected) |
| `HEAD detached at ...` | You checked out a commit or tag | [Detached HEAD](../git/git-troubleshooting-playbook.md#detached-head) |
| `Unable to create '.git/index.lock'` | A Git process is running or crashed | [Lock file](../git/git-troubleshooting-playbook.md#lock-file) |
| `Permission denied (publickey)`, `403`, `Authentication failed` | Wrong key, account or token | [Authentication failures](../git/git-troubleshooting-playbook.md#authentication-failures) |
| File over 100 MB rejected | GitHub's file size limit | [Large files](../git/git-troubleshooting-playbook.md#large-files) |
| Every line of a file shows as changed | CRLF versus LF | [Line endings](../git/git-troubleshooting-playbook.md#line-endings) |
| A commit went to the wrong branch | Switched branches late | [Commit on the wrong branch](../git/git-troubleshooting-playbook.md#commit-on-the-wrong-branch) |
| Lost commits or a deleted branch | Reset or branch deletion | [Recover lost work](../git/git-troubleshooting-playbook.md#recover-lost-work) |
| A password or token was committed | Credential exposure | [Exposed credential](../git/git-troubleshooting-playbook.md#exposed-credential), [If a secret leaks](../operations/server-administration/secrets-management.md#if-a-secret-leaks) |
| A workflow does not start or fails to parse | Invalid YAML, wrong trigger or path filter | [Workflow YAML validation](../git/github-actions/yaml-validation.md), [Debugging a failing run](../git/github-actions/github-actions-cheat-sheet.md#debugging-a-failing-run) |
| An Actions step lacks permission | Missing `permissions:` entry | [Permissions and security](../git/github-actions/github-actions-cheat-sheet.md#permissions-and-security) |

## Linux and services

| You see | Usual cause | Go to |
| --- | --- | --- |
| Service fails with status 203 or 217 | Bad `ExecStart` path or missing `User=` | [systemd troubleshooting](../systems/linux/systemd-services-and-timers.md#troubleshooting) |
| Works in a terminal, fails as a service | Different environment and working directory | [systemd troubleshooting](../systems/linux/systemd-services-and-timers.md#troubleshooting) |
| Edited a unit file and nothing changed | Missing `daemon-reload` | [Day-to-day commands](../systems/linux/systemd-services-and-timers.md#day-to-day-commands) |
| `Address already in use` | Another process holds the port | [Processes](../systems/linux/linux-command-line-cheat-sheet.md#processes) |
| `No space left on device` | Full disk or exhausted inodes | [Disk and memory](../systems/linux/linux-command-line-cheat-sheet.md#disk-and-memory), [Cleaning up containers](../operations/deployment/docker-and-compose-essentials.md#cleaning-up) |
| `Permission denied` on a file | Ownership or mode | [Permissions and ownership](../systems/linux/linux-command-line-cheat-sheet.md#permissions-and-ownership) |
| Locked out after enabling a firewall | SSH was not allowed first | [Before you enable it](../systems/linux/firewall-basics-with-ufw.md#before-you-enable-it) |
| SSH refuses a key or hangs | Key permissions, server settings or network | [SSH on Ubuntu](../systems/linux/ssh-on-ubuntu.md) |
| A scheduled job did not run | Timer not enabled or missed run | [Schedule with a timer](../systems/linux/systemd-services-and-timers.md#schedule-with-a-timer) |
| Logs fill the disk | No rotation | [Rotate and retain logs](../operations/server-administration/logging-and-monitoring-basics.md#rotate-and-retain-logs) |
| Computer will not boot from an external drive | UEFI fallback path or boot order | [Portable UEFI Linux](../systems/linux/portable-uefi-linux-external-drive-boot.md), [Standalone USB UEFI fallback](../systems/linux/standalone-usb-uefi-fallback.md) |
| `error: invalid environment block` at boot | GRUB's environment block was damaged, usually by power loss | [GRUB environment block recovery](../systems/linux/grub-invalid-environment-block-recovery.md) |
| Boot stops at an `(initramfs)` prompt | Root filesystem needs a check | [Scenario B: initramfs](../systems/linux/grub-invalid-environment-block-recovery.md#b-stuck-at-initramfs) |
| `A stop job is running for Unattended Upgrades Shutdown` | An update is still installing at shutdown | [What runs, and when](../systems/linux/unattended-upgrades-operations.md#what-runs-and-when) |
| `Could not get lock /var/lib/dpkg/lock-frontend` | Another apt or dpkg job holds the lock | [A job that will not stop](../systems/linux/unattended-upgrades-operations.md#a-job-that-will-not-stop) |
| An update job appears frozen for many minutes | A slow package, DKMS compile or initramfs rebuild | [Is it working or hung](../systems/linux/unattended-upgrades-operations.md#is-it-working-or-hung) |
| A process survives `kill -9` | It is in uninterruptible sleep, or already a zombie | [States tell you whether killing will work](../systems/linux/process-management-and-signals.md#states-tell-you-whether-killing-will-work) |
| A killed service keeps coming back | systemd restarted it | [Services belong to systemd](../systems/linux/process-management-and-signals.md#services-belong-to-systemd) |
| A 2–4 GB machine freezes or swaps constantly | No compressed swap, or a compositor on a slow CPU | [Low-RAM desktop tuning](../systems/linux/low-ram-desktop-tuning.md) |
| A modern installer refuses to run, or the live session is unusable | RAM below the flavour's minimum | [Choosing a distribution for 64-bit legacy hardware](../systems/linux/legacy-64bit-distribution-choice.md#the-two-candidates) |
| A 2000s BIOS ignores the USB installer | USB boot implementation or the write mode | [Install from a USB stick](../systems/linux/legacy-64bit-distribution-choice.md#install-from-a-usb-stick-on-legacy-bios) |
| `Permission denied` on a file you own | A parent directory lacks the execute bit, or the mount is `noexec` | [Permissions](../learning/programming-foundations/06-linux-basics.md#8-permissions) |
| `ssh: connect to host … port 22: Connection refused` | `sshd` is not running, or the firewall blocks it | [Services and systemctl](../learning/programming-foundations/06-linux-basics.md#10-services-with-systemd) |

## Windows

| You see | Usual cause | Go to |
| --- | --- | --- |
| Script blocked, `running scripts is disabled` | Execution policy | [Execution policy and scripts](../systems/windows/powershell-and-winget-cheat-sheet.md#execution-policy-and-scripts) |
| Network stack misbehaving | Corrupt Winsock or IP state | [Network commands](../systems/windows/powershell-and-winget-cheat-sheet.md#network), [Quick references](../systems/windows/powershell-and-winget-cheat-sheet.md) |
| Windows files are damaged | System file corruption | [Repair and diagnostics](../systems/windows/powershell-and-winget-cheat-sheet.md#repair-and-diagnostics-administrator) |
| Dual boot lost or setup stuck at OOBE | Boot configuration or setup flow | [Windows 10 OOBE and dual-boot recovery](../systems/windows/windows-10-oobe-and-dual-boot-recovery.md) |
| Environment variable change not seen | Existing terminals keep old values | [Environment variables and PATH](../systems/windows/powershell-and-winget-cheat-sheet.md#environment-variables-and-path) |

## Network and DNS

| You see | Usual cause | Go to |
| --- | --- | --- |
| Port light on but no link, `NO-CARRIER`, `Link detected: no` | Cable, port or chip fault, or speed negotiation | [Diagnosis ladder](../networking/ethernet-link-troubleshooting/diagnosis-ladder.md), [Linux link commands](../networking/ethernet-link-troubleshooting/linux-link-commands.md) |
| No internet at all | Failure at some layer | [The method](../networking/network-troubleshooting-toolkit.md#the-method) |
| Pages fail but pinging an address works | DNS | [DNS common failures](../networking/dns-basics-and-troubleshooting.md#common-failures) |
| `NXDOMAIN`, `SERVFAIL` | Missing record or resolver problem | [DNS common failures](../networking/dns-basics-and-troubleshooting.md#common-failures) |
| `Connection refused` versus timeout | Nothing listening versus dropped packets | [Symptom to cause](../networking/network-troubleshooting-toolkit.md#symptom-to-cause) |
| Service reachable inside but not from outside | Firewall, port forward or NAT | [Router port forwarding](../networking/home-routers/router-port-forwarding.md), [Firewall basics](../systems/linux/firewall-basics-with-ufw.md) |
| Address starts with `169.254` | DHCP did not answer | [LAN setup and DHCP](../networking/home-routers/lan-setup-and-dhcp.md) |
| Old address still returned after a DNS change | Cached until the TTL ends | [Caches and TTL](../networking/dns-basics-and-troubleshooting.md#caches-and-ttl) |
| Certificate name mismatch | Wrong name on the certificate | [Symptom to cause](../networking/network-troubleshooting-toolkit.md#symptom-to-cause), [Self-signed certificates](../backend/security/self-signed-certificates.md) |
| Devices on different VLANs cannot talk | Missing route or filter | [VLANs and PVIDs](../networking/routing-and-addressing/vlans-and-pvids.md), [Routing tables](../networking/routing-and-addressing/routing-tables.md) |
| A local name works on the server but not on phones | Firewall, network profile, or the client is not using your resolver | [Domain names and client settings](../networking/local-dns-and-intranet-hosting/local-domain-names-and-client-config.md#troubleshooting-table) |
| `NXDOMAIN` for a private name that exists | A public resolver in the second DHCP field answered first | [Why a public second resolver breaks private names](../networking/local-dns-and-intranet-hosting/dns-failover-security-and-capacity.md#why-a-public-second-resolver-breaks-private-names) |
| A phone ignores the local DNS entirely | Private DNS or a browser's encrypted DNS bypasses it | [How clients behave](../networking/local-dns-and-intranet-hosting/local-domain-names-and-client-config.md#how-clients-behave) |
| A browser forces HTTPS on a local name | A `.dev`/`.app` name, or HTTPS-only mode | [Choose the name](../networking/local-dns-and-intranet-hosting/local-domain-names-and-client-config.md#choose-the-name) |
| A certificate warning on an intranet site | Self-signed or untrusted internal CA | [TLS on a LAN](../networking/local-dns-and-intranet-hosting/intranet-web-hosting.md#tls-on-a-lan) |
| Everyone loses DNS when one machine is off | A single resolver, with a public one in the second field | [Available choices for a second resolver](../networking/local-dns-and-intranet-hosting/dns-failover-security-and-capacity.md#available-choices-for-a-second-resolver) |
| Realtek link flaps, drops after suspend, or needs `r8168` | Driver revision or power management | [r8169 against r8168](../networking/ethernet-link-troubleshooting/realtek-rtl8168-ethtool-and-persistence.md#r8169-against-r8168) |
| A forced 100 Mbps link is the only working speed | Cable or port pair fault | [Physical causes](../networking/ethernet-link-troubleshooting/realtek-rtl8168-ethtool-and-persistence.md#physical-causes-worth-ruling-out) |

## Web applications and databases

| You see | Usual cause | Go to |
| --- | --- | --- |
| `502 Bad Gateway` from Nginx | The application is down or on a different address | [Nginx reverse proxy](../operations/nginx/nginx-reverse-proxy-practical-guide.md), then [read the service logs](../systems/linux/systemd-services-and-timers.md#read-logs) |
| Django `CSRF verification failed` or cookie problems | Host, origin or cookie settings | [Web security for Django hosts](../backend/security/web-security-django-hosts-csrf-and-spa-cookies.md) |
| Page works for admins only or leaks private data | Missing object-level permission checks | [Sessions, permissions and private storage](../backend/security/sessions-permissions-and-private-storage.md) |
| Many near-identical queries per request | N+1 queries | [Django query patterns](../backend/databases/sql-indexing-and-migrations-cheat-sheet.md#django-query-patterns) |
| A query is slow | Missing or unused index | [Find slow queries](../backend/databases/sql-indexing-and-migrations-cheat-sheet.md#find-slow-queries) |
| A migration locks a busy table | Unsafe schema change | [Safe migrations](../backend/databases/sql-indexing-and-migrations-cheat-sheet.md#safe-migrations) |
| `database is locked` with SQLite | Concurrent writers | [SQLite concurrency](../backend/databases/sqlite-concurrency-wal-json-and-emr.md) |
| Site slows or fails under load | Capacity or queueing | [Concurrency and capacity planning](../operations/data-and-reliability/concurrency-and-capacity-planning.md), [Django traffic spikes](../backend/django/django-orm-traffic-spikes-and-request-queuing.md) |
| Duplicate records after a retry | A non-idempotent write | [Idempotency and concurrency](../backend/apis/http-api-design-checklist.md#idempotency-and-concurrency) |
| Tests pass locally but fail in CI | Version or environment difference | [Make tests reliable](../backend/testing/testing-django-and-flask-with-pytest.md#make-tests-reliable) |
| Blank page after deploying a Vue app | Wrong base path or missing route fallback | [Node and frontend troubleshooting](../frontend/node-and-frontend-tooling.md#troubleshooting) |
| CORS error in the browser console | The API did not allow that origin; fix with a header or a proxy | [CORS](../learning/programming-foundations/02-http-and-json.md#14-cors) |
| 500 with no message in the browser | The traceback is in the server log, not the response | [Reading errors and logs](../learning/programming-foundations/03-errors-and-logs.md) |
| Login works, then every request is 401 | The token is stored but not sent, or the session cookie is blocked | [Login and permissions](../learning/programming-foundations/05-login-and-permissions.md) |
| Data appears, then vanishes after a redeploy | The app is writing to a development SQLite file inside the image | [Backups](../learning/programming-foundations/04-databases-and-sql.md#18-backups) |

## Containers

| You see | Usual cause | Go to |
| --- | --- | --- |
| Container exits immediately | The main process crashed | [Docker troubleshooting](../operations/deployment/docker-and-compose-essentials.md#troubleshooting) |
| App cannot reach the database at `localhost` | `localhost` is the container itself | [Docker troubleshooting](../operations/deployment/docker-and-compose-essentials.md#troubleshooting) |
| A port is open to the world despite the firewall | Published ports bypass `ufw` | [Containers bypass ufw](../systems/linux/firewall-basics-with-ufw.md#containers-bypass-ufw) |
| Files created by a container belong to root | Container runs as root | [Docker troubleshooting](../operations/deployment/docker-and-compose-essentials.md#troubleshooting) |
| Dev container will not build or forwards no port | Image, engine or bind address | [Dev Containers troubleshooting](../ide/dev-containers-and-remote-development.md#troubleshooting) |

## Python and Node tooling

| You see | Usual cause | Go to |
| --- | --- | --- |
| `externally-managed-environment` | Protected system Python | [Python packaging troubleshooting](../software-design/references/python-packaging-and-tooling.md#troubleshooting) |
| `ModuleNotFoundError` | Wrong interpreter or missing install | [Python packaging troubleshooting](../software-design/references/python-packaging-and-tooling.md#troubleshooting), [Common problems in VS Code](../ide/python-environments-and-testing-in-vscode.md#common-problems) |
| Imports underlined but the code runs | Editor uses a different interpreter | [Common problems in VS Code](../ide/python-environments-and-testing-in-vscode.md#common-problems) |
| `ERESOLVE`, `EACCES`, unsupported engine | npm dependency or permission issue | [Node and frontend troubleshooting](../frontend/node-and-frontend-tooling.md#troubleshooting) |
| `process is not defined` in browser code | Vite uses `import.meta.env` | [Node and frontend troubleshooting](../frontend/node-and-frontend-tooling.md#troubleshooting) |
| `command not found: python` | The virtual environment is not active | [Linux basics](../learning/programming-foundations/06-linux-basics.md) |
| `EADDRINUSE: address already in use` | An old dev server still holds the port | [Processes and ports](../learning/programming-foundations/06-linux-basics.md#9-processes-and-ports) |
| Tests pass alone and fail together | Shared state or order dependence between tests | [How to write one good test](../learning/programming-foundations/07-testing.md#3-how-to-write-one-good-test) |

## Android

| You see | Usual cause | Go to |
| --- | --- | --- |
| `INSTALL_FAILED_UPDATE_INCOMPATIBLE` | Different signing key | [Install and manage apps](../android/build-and-toolchains/adb-and-gradle-cheat-sheet.md#install-and-manage-apps), [Signing keys](../android/signing-and-release/android-signing-keys-and-github-secrets.md) |
| Device shows `unauthorized` or `offline` | USB debugging authorization or cable | [Connect a device](../android/build-and-toolchains/adb-and-gradle-cheat-sheet.md#connect-a-device) |
| `SDK location not found`, `Unsupported class file major version` | Missing SDK path or wrong JDK | [Common errors](../android/build-and-toolchains/adb-and-gradle-cheat-sheet.md#common-errors), [Java setup](../android/build-and-toolchains/java-setup-for-android-projects-on-linux.md) |
| KSP, kapt or incremental build failures | Stale generated metadata | [Build and cache troubleshooting](../android/build-and-toolchains/build-cache-troubleshooting.md) |
| App behaves differently on an older Android version | API level differences | [Android compatibility](../android/compatibility/README.md) |
| The phone cannot reach a development server | Wrong address or blocked port | [Reach a local server from the device](../android/build-and-toolchains/adb-and-gradle-cheat-sheet.md#reach-a-local-server-from-the-device), [Device diagnostics](../android/devices-and-ui/device-diagnostics-and-network-connections.md) |
| The emulator cannot reach your local server | `localhost` means the device; the host is `10.0.2.2` | [Local network only](../learning/programming-foundations/08-deployment-and-networking.md) |
| State disappears when the screen rotates | State held in the composable or activity instead of a ViewModel | [State](../learning/programming-foundations/12-android-basics.md#5-state) |
| Works in debug, breaks in the release build | R8 removed code reached only through reflection or serialization | [Building and signing](../learning/programming-foundations/12-android-basics.md#14-building-and-signing) |
| Wi-Fi device discovery stops working on newer Android | Local-network permission once the app targets API 37 | [Permissions](../learning/programming-foundations/12-android-basics.md#9-permissions) |

## Security incidents

| Situation | First action | Go to |
| --- | --- | --- |
| A secret reached a repository, log or chat | Revoke or rotate it first | [If a secret leaks](../operations/server-administration/secrets-management.md#if-a-secret-leaks), [History rewrites](../git/history-rewrites-and-secret-cleanup.md) |
| You suspect a server was accessed | Preserve logs, then contain | [Incident first steps](../operations/server-administration/logging-and-monitoring-basics.md#incident-first-steps), [Server hardening audit commands](../operations/server-administration/server-hardening-checklist.md#audit-commands) |
| Data was lost or corrupted | Stop writes, find the last good backup | [Backup strategy and restore](../operations/server-administration/backup-strategy-and-restore.md), [Verification and recovery](../verification-and-recovery/README.md) |

If nothing here matches, start from the [main index](../README.md) or the [glossary](glossary.md).
