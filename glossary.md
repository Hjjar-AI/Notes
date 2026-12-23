# Glossary

Short definitions of terms used across the guides, with a link to where each is used in practice. Entries are sorted alphabetically.

| Term | Meaning | Read more |
| --- | --- | --- |
| ACL (access control list) | A list of rules that permit or deny traffic or access | [Access control lists](Networking/Home%20Routers/Access%20Control%20Lists.md) |
| ADB | Android Debug Bridge, the command line tool for talking to a device | [ADB and Gradle cheat sheet](Android/adb-and-gradle-cheat-sheet.md) |
| API level | The integer that identifies an Android platform version | [Android compatibility](Android/Compatibility/README.md) |
| Bind address | The network address a server listens on. `127.0.0.1` accepts local connections only; `0.0.0.0` accepts all. | [Docker troubleshooting](Operations/docker-and-compose-essentials.md#troubleshooting) |
| Bisect | Binary search through commits to find the one that introduced a bug | [Find a regression](Git/git-cheat-sheet.md#find-a-regression) |
| Cache | Stored results reused to avoid repeating work | [Django caching](Backend/Caching/Django%20Caching.md) |
| CI (continuous integration) | Automated builds and tests run on each change | [GitHub Actions cheat sheet](Git/Workflows/github-actions-cheat-sheet.md) |
| CIDR | Notation such as `192.168.1.0/24` that gives a network address and prefix length | [Subnetting](Networking/Routing%20and%20Addressing/Subnetting.md) |
| Cherry-pick | Copy one commit onto the current branch | [Combine work](Git/git-cheat-sheet.md#combine-work) |
| CNAME | A DNS record that makes one name an alias for another | [Record types](Networking/dns-basics-and-troubleshooting.md#record-types) |
| CORS | Browser rules about which web origins may call an API | [Security section of the API checklist](Backend/APIs/http-api-design-checklist.md#security) |
| CRUD | Create, read, update, delete: the basic data operations | [Resources and methods](Backend/APIs/http-api-design-checklist.md#resources-and-methods) |
| CSRF | Cross-site request forgery: tricking a signed-in browser into sending an unwanted request | [Web security for Django hosts](Backend/Security/Web%20Security%20-%20Django%20Hosts%2C%20CSRF%2C%20and%20SPA%20Cookies.md) |
| Daemon | A program that runs in the background, such as the Gradle or Docker daemon | [systemd services and timers](Systems/Linux/systemd-services-and-timers.md) |
| Detached HEAD | A Git state where `HEAD` points at a commit instead of a branch | [Detached HEAD](Git/git-troubleshooting-playbook.md#detached-head) |
| DHCP | The service that hands out IP addresses on a network | [LAN setup and DHCP](Networking/Home%20Routers/LAN%20Setup%20and%20DHCP.md) |
| DMZ | A host exposed to the Internet with minimal filtering | [DMZ host](Networking/Home%20Routers/DMZ%20Host.md) |
| DNS | The system that maps names to addresses | [DNS basics](Networking/dns-basics-and-troubleshooting.md) |
| Fast-forward | A merge that only moves a branch pointer, creating no merge commit | [Sync](Git/git-cheat-sheet.md#sync) |
| Fixture | Test setup code that pytest supplies to tests | [pytest basics](Backend/testing-django-and-flask-with-pytest.md#pytest-basics) |
| Gradle wrapper | The `gradlew` script that downloads and runs the project's pinned Gradle version | [Gradle tasks](Android/adb-and-gradle-cheat-sheet.md#gradle-tasks) |
| Health check | A cheap request that shows whether a service can serve | [What to monitor](Operations/logging-and-monitoring-basics.md#what-to-monitor) |
| Idempotent | Safe to repeat: repeating the request leaves the same final state | [Idempotency and concurrency](Backend/APIs/http-api-design-checklist.md#idempotency-and-concurrency) |
| Index (database) | A structure that speeds lookups at the cost of writes and space | [Index types](Backend/Databases/sql-indexing-and-migrations-cheat-sheet.md#index-types-and-when-to-use-them) |
| Index (Git) | The staging area that holds the next commit | [The working model](Git/daily-work-and-recovery.md#the-working-model) |
| JSONC | JSON that allows comments, used by VS Code configuration files | [VS Code settings](IDE/vscode-settings-tasks-and-launch.md) |
| Lock file | A file recording exact dependency versions | [Lock and pin dependencies](Software%20Design/References/python-packaging-and-tooling.md#lock-and-pin-dependencies) |
| LTS | Long-term support release of software such as Node or Ubuntu | [Install and manage Node](Design%20and%20Documents/Frontend/node-and-frontend-tooling.md#install-and-manage-node) |
| Migration | A versioned change to a database schema | [Safe migrations](Backend/Databases/sql-indexing-and-migrations-cheat-sheet.md#safe-migrations) |
| N+1 query | One query for a list plus one more per item | [Django query patterns](Backend/Databases/sql-indexing-and-migrations-cheat-sheet.md#django-query-patterns) |
| NAT | Translation between private and public addresses | [Router port forwarding](Networking/Home%20Routers/Router%20Port%20Forwarding.md) |
| OOBE | Windows out-of-box experience, the first-run setup | [Windows 10 OOBE recovery](Systems/Windows/Windows%2010%20-%20OOBE%20and%20Dual-Boot%20Recovery.md) |
| PATH | The list of folders searched for commands | [Environment and shell](Systems/Linux/linux-command-line-cheat-sheet.md#environment-and-shell) |
| Port forwarding | Sending traffic that arrives at a router port to a chosen internal host | [Router port forwarding](Networking/Home%20Routers/Router%20Port%20Forwarding.md) |
| PVID | Port VLAN ID, the VLAN assigned to untagged frames on a port | [VLANs and PVIDs](Networking/Routing%20and%20Addressing/VLANs%20and%20PVIDs.md) |
| Rebase | Replay commits on top of another base | [Combine work](Git/git-cheat-sheet.md#combine-work) |
| Reflog | Git's record of where `HEAD` has been, used to recover lost commits | [Recover lost work](Git/git-troubleshooting-playbook.md#recover-lost-work) |
| Reverse proxy | A server that receives requests and forwards them to an application | [Nginx reverse proxy](Operations/Nginx/Nginx%20Reverse%20Proxy%20-%20Practical%20Guide.md) |
| RPO / RTO | How much data loss and how much downtime you can accept | [Set recovery targets](Operations/backup-strategy-and-restore.md#set-recovery-targets) |
| Secret | A value that grants access, such as a token or private key | [Secrets management](Operations/secrets-management.md) |
| Service unit | A systemd file that describes how to run a service | [Write a service](Systems/Linux/systemd-services-and-timers.md#write-a-service) |
| SPA | Single-page application: a browser app that loads once and routes in the client | [Vue SPA design and delivery](Design%20and%20Documents/Frontend/Vue/Vue%20SPA%20-%20Design%20and%20Delivery.md) |
| Squash | Combine several commits into one | [Choose a merge method](Git/commit-messages-and-pull-requests.md#choose-a-merge-method) |
| Stash | A temporary shelf for uncommitted changes | [Stash](Git/git-cheat-sheet.md#stash) |
| Subnet | A range of addresses that share a network prefix | [Subnetting](Networking/Routing%20and%20Addressing/Subnetting.md) |
| TLS | The encryption protocol behind HTTPS | [Configuring HTTPS servers](Operations/Nginx/References/Configuring%20HTTPS%20servers.md) |
| TTL | How long a DNS answer may be cached | [Caches and TTL](Networking/dns-basics-and-troubleshooting.md#caches-and-ttl) |
| UEFI | The firmware interface that starts the operating system | [UEFI boot order](Systems/Shared%20Administration/UEFI%20Boot%20Order%20-%20HP%20Pavilion.md) |
| Upstream | The remote branch a local branch tracks; also a server that a proxy forwards to | [Branches](Git/git-cheat-sheet.md#branches) |
| venv | A Python virtual environment | [Python environments](IDE/python-environments-and-testing-in-vscode.md) |
| VLAN | A virtual LAN that separates traffic on shared hardware | [VLANs and PVIDs](Networking/Routing%20and%20Addressing/VLANs%20and%20PVIDs.md) |
| WAL | Write-ahead log: changes are logged before they are applied. SQLite and PostgreSQL both use one. | [SQLite concurrency, WAL](Backend/Databases/SQLite%20-%20Concurrency%2C%20WAL%2C%20JSON%2C%20and%20EMR.md) |
| Wheel | A built Python package that installs without compiling | [Build and publish a package](Software%20Design/References/python-packaging-and-tooling.md#build-and-publish-a-package) |
| Worktree | A second working directory attached to the same Git repository | [Linked worktree](Git/daily-work-and-recovery.md#work-in-parallel-with-a-linked-worktree) |

[Symptom index](symptom-index.md) · [Main index](README.md)
