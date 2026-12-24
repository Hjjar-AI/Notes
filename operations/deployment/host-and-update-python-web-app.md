# Host and update a Python web app

## Prepare an isolated deployment

1. Pin the supported Python interpreter and dependencies. Identify native system dependencies for PDF rendering, fonts, database drivers or cryptographic libraries. Probe imports inside the same environment the service will use.
2. Separate the source, collected static assets, private data, logs, backups and config. Run the service under a dedicated account, with write access to its data locations and read access to its required files. Keep protected media out of publicly served static directories.
3. Describe the public URL, private application listener, reverse proxy, TLS identity, allowed hosts and forwarding headers in the deployment contract. Make production settings explicit. A static-IP endpoint needs a certificate valid for the IP in use. Check what the actual clients trust.
4. Decide how jobs, email and notification providers will be enabled. Verify the environment variables and select an isolated destination for delivery tests. Local rendering and provider delivery establish different outcomes.

## Activate and verify

Prepare the service/proxy configuration and certificate before reloading either daemon. Use the service's configuration check, confirm ownership of the listener and inspect existing routing. Back up the database and application-owned files before changing live state. Review the migration plan and compatibility with any still-deployed clients.

After activation, verify private application health and the external route separately. Check the TLS identity, actual HTTP response, authenticated path where authorized, protected data access, static files and representative application behavior. A working static page alone covers only the static route. Record the known-good source, configuration, schema and deployed artifact.

## Recover from a partial update

Keep the previous build and configuration. Switching the executable back may be inadequate after an incompatible schema or data migration. Define when to switch traffic back, when to roll forward, and when restoration is required. Capture the failed boundary before pruning logs. Retain backups under the deployment's retention policy and rehearse recovery on a separate target.

Adapted from the procedure in [Lects deployment](../../../IT%20Projects/Lects/docs/deployment.md), [Clinic setup](../../../IT%20Projects/Clinic/backend/docs/setup.md), [Clinic operations](../../../IT%20Projects/Clinic/backend/docs/operations.md), and [Mukhtabir deployment](../../../IT%20Projects/Mukhtabir/backend/docs/guides/DEPLOYMENT.md). The [PostgreSQL guide](../data-and-reliability/postgresql-setup-and-restore.md) covers database-specific steps.
