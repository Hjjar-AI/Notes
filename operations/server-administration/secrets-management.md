# Secrets management

A secret is any value that grants access: passwords, API tokens, private keys, database URLs with credentials, signing keys and session signing keys. This page covers where to keep them, how to pass them to programs, and what to do when one leaks. Detailed cleanup after a commit is in [History rewrites and secret cleanup](../../git/history-rewrites-and-secret-cleanup.md).

- [Rules](#rules)
- [Where each kind of secret lives](#where-each-kind-of-secret-lives)
- [Local development](#local-development)
- [Servers](#servers)
- [Containers](#containers)
- [CI and GitHub](#ci-and-github)
- [Prevent accidental commits](#prevent-accidental-commits)
- [Rotate and revoke](#rotate-and-revoke)
- [If a secret leaks](#if-a-secret-leaks)

## Rules

1. Never commit a secret, even to a private repository. Repositories get copied, shared and made public.
2. Give each environment (development, test, production) its own secrets. A development leak should never expose production.
3. Give each secret the least access it needs, such as a database account that cannot drop tables.
4. Never put secrets in URLs, command-line arguments (visible to other users in `ps`), client-side code or logs.
5. Assume a secret that appeared anywhere public is compromised. Rotate it.
6. Use synthetic values in documentation and examples, as this library does.

## Where each kind of secret lives

| Secret | Keep it in | Notes |
| --- | --- | --- |
| Application settings and API keys on one server | Environment file readable only by the service account | Mode `640`, outside the web root |
| Database password | Same, or a Docker/Compose secret file | Also bind the database to localhost |
| TLS private key | `/etc/ssl/private` or the certificate tool's directory, mode `600` | Do not copy it between machines casually |
| SSH private key | `~/.ssh`, mode `600`, passphrase protected | Public key goes to servers; private key stays |
| Android signing keystore | Offline backup plus protected CI secrets | See [Android signing keys and GitHub secrets](../../android/signing-and-release/android-signing-keys-and-github-secrets.md) |
| CI tokens | The CI platform's secret store | Scope them to one repository where possible |
| Personal passwords | A password manager | Not text files or chat |

## Local development

```text
# .env  (never committed)
DJANGO_SECRET_KEY=replace-with-a-random-value
DATABASE_URL=postgres://app:replace-me@127.0.0.1:5432/app
```

```text
# .env.example  (committed; synthetic values only)
DJANGO_SECRET_KEY=change-me
DATABASE_URL=postgres://user:password@127.0.0.1:5432/dbname
```

Add `.env` to `.gitignore` before creating it. Load it with your framework or a loader such as `python-dotenv`, and read values from `os.environ`. Generate random values rather than inventing them:

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(50))"
openssl rand -base64 32
```

In VS Code, point a launch configuration at an `envFile` instead of embedding values; see [launch configurations](../../ide/vscode-settings-tasks-and-launch.md#launch-configurations-and-debugging).

## Servers

With systemd, keep values in a file that only the service reads and load it with `EnvironmentFile=`:

```bash
sudo install -d -m 750 -o root -g myapp /etc/myapp
sudo install -m 640 -o root -g myapp /dev/null /etc/myapp/env
sudo nano /etc/myapp/env      # add KEY=value lines
```

See the unit example in [systemd services and timers](../../systems/linux/systemd-services-and-timers.md#write-a-service). Environment variables are visible to the process owner and to root, and they may appear in crash reports, so avoid printing the environment in logs. Backups of `/etc/myapp` are as sensitive as the secrets; encrypt them.

## Containers

- Do not `COPY` `.env` or key files into an image and do not pass secrets as build arguments; both remain in image layers.
- At run time use `env_file` for low-risk configuration and Docker or Compose **secrets** for credentials, as in [the Compose example](../deployment/docker-and-compose-essentials.md#compose-for-an-app-and-its-database).
- Many official images support `*_FILE` variables (for example `POSTGRES_PASSWORD_FILE`) so the secret is read from a mounted file.

## CI and GitHub

- Store values in **Settings, Secrets and variables, Actions**, then reference `${{ secrets.NAME }}`. Secrets are masked in logs but can still leak if a step prints a transformed value or a workflow runs untrusted code.
- Give workflows `permissions: contents: read` by default and use environments with required reviewers for production credentials. See the [GitHub Actions cheat sheet](../../git/github-actions/github-actions-cheat-sheet.md#permissions-and-security).
- Pull requests from forks do not receive secrets. Do not weaken that to make a check pass.
- Prefer short-lived credentials (OpenID Connect to a cloud provider) over long-lived stored keys where the provider supports it.

## Prevent accidental commits

| Control | How |
| --- | --- |
| Ignore files | `.gitignore` entries for `.env`, `*.pem`, `*.key`, `*.keystore`, `secrets/` |
| Pre-commit scan | A hook that runs a secret scanner such as `gitleaks` or `detect-secrets` on staged changes |
| Repository scanning | GitHub secret scanning and push protection where available |
| Review | Look for credentials in every diff, including test fixtures and copied logs |
| History scan | Run a scanner over the full history before making a repository public |

`.gitignore` only affects untracked files. A file already committed stays tracked until you remove it with `git rm --cached`, and it remains in history. See [Repository hygiene](../../git/repository-hygiene.md).

## Rotate and revoke

Plan rotation before you need it.

1. Create the new secret.
2. Deploy it alongside the old one if the service can accept both (two API keys, or a dual-credential window).
3. Switch the application, then confirm it works.
4. Revoke the old secret and confirm nothing still uses it by checking logs for authentication failures.

Rotate when someone with access leaves, when a device is lost, after a suspected exposure, and on a regular schedule for high-value keys. Signing keys for published apps are difficult to rotate, so protect them accordingly.

## If a secret leaks

1. **Revoke or rotate it immediately.** Removal from Git history does not undo exposure, because copies and caches exist.
2. Check the provider's audit log for use of the credential during the exposure window.
3. Replace it everywhere it was used, then clean the repository history if appropriate, following [History rewrites and secret cleanup](../../git/history-rewrites-and-secret-cleanup.md).
4. Find how it was exposed (commit, log, screenshot, chat) and close that path.
5. Notify affected people if their data may have been accessed, according to your obligations.

Related: [Server hardening checklist](server-hardening-checklist.md), [Self-signed certificates](../../backend/security/self-signed-certificates.md). [Operations index](../README.md)

## Scanning Git history without leaking findings

Pin the scanner archive by checksum and scan all refs with full redaction, for example `gitleaks git . --log-opts=--all --redact=100`. Write the report with mode 600, print only the finding count to public logs, and treat a timeout or empty report as an incomplete scan, not a pass. A found secret must still be revoked or rotated.

*From Aqaqeer verification scripts supplied on 23 December 2026; not re-run here.*
