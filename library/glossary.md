# Glossary

Short definitions of terms used across the guides, with a link to where each is used in practice. Entries are sorted alphabetically.

| Term | Meaning | Read more |
| --- | --- | --- |
| ACL (access control list) | A list of rules that permit or deny traffic or access | [Access control lists](../networking/home-routers/access-control-lists.md) |
| ADB | Android Debug Bridge, the command line tool for talking to a device | [ADB and Gradle cheat sheet](../android/build-and-toolchains/adb-and-gradle-cheat-sheet.md) |
| AP isolation | A router or access-point setting that stops wireless clients from reaching each other, so they cannot reach a local server | [Router isolation](../networking/local-dns-and-intranet-hosting/dns-failover-security-and-capacity.md#router-isolation) |
| API level | The integer that identifies an Android platform version | [Android compatibility](../android/compatibility/README.md) |
| Bind address | The network address a server listens on. `127.0.0.1` accepts local connections only; `0.0.0.0` accepts all. | [Docker troubleshooting](../operations/deployment/docker-and-compose-essentials.md#troubleshooting) |
| Bisect | Binary search through commits to find the one that introduced a bug | [Find a regression](../git/git-cheat-sheet.md#find-a-regression) |
| Cache | Stored results reused to avoid repeating work | [Django caching](../backend/caching/django-caching.md) |
| CGNAT | Carrier-grade NAT: your provider shares one public address between many customers, so port forwarding is impossible | [Deployment and networking](../learning/programming-foundations/08-deployment-and-networking.md#5-routers-port-forwarding-and-cgnat) |
| CI (continuous integration) | Automated builds and tests run on each change | [GitHub Actions cheat sheet](../git/github-actions/github-actions-cheat-sheet.md) |
| CIDR | Notation such as `192.168.1.0/24` that gives a network address and prefix length | [Subnetting](../networking/routing-and-addressing/subnetting.md) |
| Cherry-pick | Copy one commit onto the current branch | [Combine work](../git/git-cheat-sheet.md#combine-work) |
| CNAME | A DNS record that makes one name an alias for another | [Record types](../networking/dns-basics-and-troubleshooting.md#record-types) |
| CORS | Browser rules about which web origins may call an API | [Security section of the API checklist](../backend/apis/http-api-design-checklist.md#security) |
| CORS | Cross-Origin Resource Sharing: the browser rules that decide whether a page on one origin may read a response from another | [HTTP and JSON](../learning/programming-foundations/02-http-and-json.md#14-cors) |
| CRUD | Create, read, update, delete: the basic data operations | [Resources and methods](../backend/apis/http-api-design-checklist.md#resources-and-methods) |
| CSRF | Cross-site request forgery: tricking a signed-in browser into sending an unwanted request | [Web security for Django hosts](../backend/security/web-security-django-hosts-csrf-and-spa-cookies.md) |
| CSRF | Cross-site request forgery: another site making your logged-in browser send a request you did not intend | [Login and permissions](../learning/programming-foundations/05-login-and-permissions.md#5-csrf-and-xss) |
| Daemon | A program that runs in the background, such as the Gradle or Docker daemon | [systemd services and timers](../systems/linux/systemd-services-and-timers.md) |
| Detached HEAD | A Git state where `HEAD` points at a commit instead of a branch | [Detached HEAD](../git/git-troubleshooting-playbook.md#detached-head) |
| DHCP | The service that hands out IP addresses on a network | [LAN setup and DHCP](../networking/home-routers/lan-setup-and-dhcp.md) |
| DKMS | Dynamic Kernel Module Support: rebuilds an out-of-tree driver for each new kernel | [r8169 against r8168](../networking/ethernet-link-troubleshooting/realtek-rtl8168-ethtool-and-persistence.md#r8169-against-r8168) |
| DMZ | A host exposed to the Internet with minimal filtering | [DMZ host](../networking/home-routers/dmz-host.md) |
| DNS | The system that maps names to addresses | [DNS basics](../networking/dns-basics-and-troubleshooting.md) |
| Encrypted DNS (DoH / DoT) | Sending DNS queries over HTTPS or TLS straight to a chosen resolver, which bypasses the network's own DNS server | [How clients behave](../networking/local-dns-and-intranet-hosting/local-domain-names-and-client-config.md#how-clients-behave) |
| Fast-forward | A merge that only moves a branch pointer, creating no merge commit | [Sync](../git/git-cheat-sheet.md#sync) |
| Fixture | Test setup code that pytest supplies to tests | [pytest basics](../backend/testing/testing-django-and-flask-with-pytest.md#pytest-basics) |
| Gradle wrapper | The `gradlew` script that downloads and runs the project's pinned Gradle version | [Gradle tasks](../android/build-and-toolchains/adb-and-gradle-cheat-sheet.md#gradle-tasks) |
| grubenv | GRUB's fixed 1024-byte environment block, which stores boot state across restarts | [GRUB environment block](../systems/linux/grub-invalid-environment-block-recovery.md) |
| Health check | A cheap request that shows whether a service can serve | [What to monitor](../operations/server-administration/logging-and-monitoring-basics.md#what-to-monitor) |
| Idempotent | Safe to repeat: repeating the request leaves the same final state | [Idempotency and concurrency](../backend/apis/http-api-design-checklist.md#idempotency-and-concurrency) |
| Index (database) | A structure that speeds lookups at the cost of writes and space | [Index types](../backend/databases/sql-indexing-and-migrations-cheat-sheet.md#index-types-and-when-to-use-them) |
| Index (Git) | The staging area that holds the next commit | [The working model](../git/daily-work-and-recovery.md#the-working-model) |
| JSONC | JSON that allows comments, used by VS Code configuration files | [VS Code settings](../ide/vscode-settings-tasks-and-launch.md) |
| JWT | JSON Web Token: a signed, self-describing token a client sends instead of a session cookie; it cannot be revoked without extra state | [Login and permissions](../learning/programming-foundations/05-login-and-permissions.md#6-jwt-in-plain-words) |
| Kashida (tatweel) | Elongation of an Arabic connecting stroke, used for justification and rhythm | [Anatomy of the script](../design-and-documents/arabic-typography/calligraphy-styles-and-anatomy.md#anatomy-of-the-script) |
| Lock file | A file recording exact dependency versions | [Lock and pin dependencies](../software-design/references/python-packaging-and-tooling.md#lock-and-pin-dependencies) |
| LTS | Long-term support release of software such as Node or Ubuntu | [Install and manage Node](../frontend/node-and-frontend-tooling.md#install-and-manage-node) |
| Migration | A versioned change to a database schema | [Safe migrations](../backend/databases/sql-indexing-and-migrations-cheat-sheet.md#safe-migrations) |
| Migration | A versioned, repeatable change to a database schema, applied in order and recorded | [Databases and SQL](../learning/programming-foundations/04-databases-and-sql.md#17-migrations) |
| N+1 query | One query for a list plus one more per item | [Django query patterns](../backend/databases/sql-indexing-and-migrations-cheat-sheet.md#django-query-patterns) |
| Naskh | The Arabic book hand, used for body text and long reading | [The styles](../design-and-documents/arabic-typography/calligraphy-styles-and-anatomy.md#the-styles) |
| Nasta'liq | The hanging Persian and Urdu script, whose words cascade down from right to left | [The styles](../design-and-documents/arabic-typography/calligraphy-styles-and-anatomy.md#the-styles) |
| NAT | Translation between private and public addresses | [Router port forwarding](../networking/home-routers/router-port-forwarding.md) |
| OFL | SIL Open Font License: commercial use and embedding allowed, selling the font file alone not allowed | [What the licences allow](../design-and-documents/arabic-typography/digital-font-catalogue.md#what-the-licences-allow) |
| OOBE | Windows out-of-box experience, the first-run setup | [Windows 10 OOBE recovery](../systems/windows/windows-10-oobe-and-dual-boot-recovery.md) |
| ORM | Object-relational mapper: library code that turns database rows into objects and back, such as Django's models or SQLAlchemy | [Databases and SQL](../learning/programming-foundations/04-databases-and-sql.md#14-django-orm) |
| PATH | The list of folders searched for commands | [Environment and shell](../systems/linux/linux-command-line-cheat-sheet.md#environment-and-shell) |
| Port forwarding | Sending traffic that arrives at a router port to a chosen internal host | [Router port forwarding](../networking/home-routers/router-port-forwarding.md) |
| PVID | Port VLAN ID, the VLAN assigned to untagged frames on a port | [VLANs and PVIDs](../networking/routing-and-addressing/vlans-and-pvids.md) |
| Rebase | Replay commits on top of another base | [Combine work](../git/git-cheat-sheet.md#combine-work) |
| Recomposition | Compose re-running the functions whose state changed, rather than redrawing the whole screen | [Android basics](../learning/programming-foundations/12-android-basics.md#4-compose-basics) |
| Reflog | Git's record of where `HEAD` has been, used to recover lost commits | [Recover lost work](../git/git-troubleshooting-playbook.md#recover-lost-work) |
| Reverse proxy | A server that receives requests and forwards them to an application | [Nginx reverse proxy](../operations/nginx/nginx-reverse-proxy-practical-guide.md) |
| RPO / RTO | How much data loss and how much downtime you can accept | [Set recovery targets](../operations/server-administration/backup-strategy-and-restore.md#set-recovery-targets) |
| Secret | A value that grants access, such as a token or private key | [Secrets management](../operations/server-administration/secrets-management.md) |
| Service unit | A systemd file that describes how to run a service | [Write a service](../systems/linux/systemd-services-and-timers.md#write-a-service) |
| Snap | Canonical's sandboxed package format, mounted as loop devices and updated by `snapd` | [Remove Snap](../systems/linux/remove-snap-and-install-native-packages.md) |
| SPA | Single-page application: a browser app that loads once and routes in the client | [Vue SPA design and delivery](../frontend/vue/vue-spa-design-and-delivery.md) |
| Split-horizon DNS | Answering the same name differently inside and outside a network | [Why a public second resolver breaks private names](../networking/local-dns-and-intranet-hosting/dns-failover-security-and-capacity.md#why-a-public-second-resolver-breaks-private-names) |
| Squash | Combine several commits into one | [Choose a merge method](../git/commit-messages-and-pull-requests.md#choose-a-merge-method) |
| Stash | A temporary shelf for uncommitted changes | [Stash](../git/git-cheat-sheet.md#stash) |
| Subnet | A range of addresses that share a network prefix | [Subnetting](../networking/routing-and-addressing/subnetting.md) |
| TLS | The encryption protocol behind HTTPS | [Configuring HTTPS servers](../operations/nginx/nginx-essentials.md#https) |
| Traceback | Python's report of the call chain that led to an exception; read the last frame first, then the line that raised | [Reading errors and logs](../learning/programming-foundations/03-errors-and-logs.md#2-python-tracebacks) |
| TTL | How long a DNS answer may be cached | [Caches and TTL](../networking/dns-basics-and-troubleshooting.md#caches-and-ttl) |
| UEFI | The firmware interface that starts the operating system | [UEFI boot order](../systems/shared-administration/uefi-boot-order-hp-pavilion.md) |
| unattended-upgrades | The Debian and Ubuntu service that installs updates automatically on a timer | [unattended-upgrades operations](../systems/linux/unattended-upgrades-operations.md) |
| Upstream | The remote branch a local branch tracks; also a server that a proxy forwards to | [Branches](../git/git-cheat-sheet.md#branches) |
| venv | A Python virtual environment | [Python environments](../ide/python-environments-and-testing-in-vscode.md) |
| VLAN | A virtual LAN that separates traffic on shared hardware | [VLANs and PVIDs](../networking/routing-and-addressing/vlans-and-pvids.md) |
| WAL | Write-ahead log: changes are logged before they are applied. SQLite and PostgreSQL both use one. | [SQLite concurrency, WAL](../backend/databases/sqlite-concurrency-wal-json-and-emr.md) |
| Wheel | A built Python package that installs without compiling | [Build and publish a package](../software-design/references/python-packaging-and-tooling.md#build-and-publish-a-package) |
| Worktree | A second working directory attached to the same Git repository | [Linked worktree](../git/daily-work-and-recovery.md#work-in-parallel-with-a-linked-worktree) |
| zram | A compressed block device in RAM, used as fast swap | [Choose a memory strategy](../systems/linux/low-ram-desktop-tuning.md#choose-a-memory-strategy) |

[Symptom index](symptom-index.md) · [Main index](../README.md)
