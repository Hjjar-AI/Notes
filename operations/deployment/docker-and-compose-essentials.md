# Docker and Compose essentials

- [When containers help](#when-containers-help)
- [A Dockerfile for a Python web app](#a-dockerfile-for-a-python-web-app)
- [Compose for an app and its database](#compose-for-an-app-and-its-database)
- [Everyday commands](#everyday-commands)
- [Data, secrets and networking](#data-secrets-and-networking)
- [Cleaning up](#cleaning-up)
- [Troubleshooting](#troubleshooting)

## When containers help

| Good fit | Poor fit |
| --- | --- |
| Reproducing the same runtime on several machines | A single script on one machine that already works |
| Running a database or cache beside your app during development | Hardware that is 32-bit or very short on memory. Docker Engine needs a 64-bit host, and each container uses RAM. |
| Isolating conflicting dependency versions | Replacing proper backups. A container is not a backup. |

For plain Linux hosting without containers, see [Host and update a web app](host-and-update-python-web-app.md) and [systemd services and timers](../../systems/linux/systemd-services-and-timers.md).

## A Dockerfile for a Python web app

```dockerfile
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Copy dependency files first so this layer is cached until they change
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd --create-home appuser
USER appuser

EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "project.wsgi:application"]
```

Add a `.dockerignore` so secrets and junk never enter the image:

```text
.git
.venv
__pycache__/
*.pyc
.env
node_modules/
*.sqlite3
```

Rules of thumb:

- Pin the base image to a version, not `latest`.
- Order instructions from least to most frequently changing to use the build cache.
- Run as a non-root user.
- One main process per container. Do not run SSH inside it.
- Never `COPY` `.env` files or keys into an image. Anyone who can pull the image can read its layers.

## Compose for an app and its database

`compose.yaml`:

```yaml
services:
  web:
    build: .
    ports:
      - "127.0.0.1:8000:8000"
    env_file:
      - .env
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped

  db:
    image: postgres:16
    environment:
      POSTGRES_DB: app
      POSTGRES_USER: app
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    volumes:
      - dbdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U app -d app"]
      interval: 5s
      timeout: 3s
      retries: 10

volumes:
  dbdata:

secrets:
  db_password:
    file: ./secrets/db_password.txt
```

Points to notice:

- The database publishes no port. `web` reaches it at host name `db` on the Compose network.
- The web port is bound to `127.0.0.1`, so only a local reverse proxy can reach it. See [Nginx reverse proxy](../nginx/nginx-reverse-proxy-practical-guide.md).
- `dbdata` is a named volume, so data survives `docker compose down` but not `docker compose down -v`.
- Keep `secrets/db_password.txt` out of Git. Use a different value in every environment.
- `depends_on` with a health check waits for readiness, not just for the container to start.

## Everyday commands

| Goal | Command |
| --- | --- |
| Build and start in the background | `docker compose up -d --build` |
| Show services and state | `docker compose ps` |
| Follow logs | `docker compose logs -f web` |
| Run a command in a running service | `docker compose exec web python manage.py migrate` |
| Run a one-off container | `docker compose run --rm web python manage.py shell` |
| Open a shell | `docker compose exec web sh` |
| Restart one service | `docker compose restart web` |
| Stop and remove containers, keep volumes | `docker compose down` |
| Stop and also delete volumes (data loss) | `docker compose down -v` |
| Validate and print the merged file | `docker compose config` |
| Run an image once | `docker run --rm -it python:3.12-slim python` |
| List images and containers | `docker images`, `docker ps -a` |

## Data, secrets and networking

| Topic | Guidance |
| --- | --- |
| Persistent data | Use named volumes or bind mounts for databases and uploads. The container filesystem is disposable. |
| Backups | Back up from the database tool (for example `pg_dump`), not by copying a live data directory. Rehearse a restore as in [PostgreSQL setup and restore](../data-and-reliability/postgresql-setup-and-restore.md). |
| Configuration | Environment variables or `env_file` for non-secret settings. Docker secrets or a secret manager for credentials. |
| Ports | Publish only what a person or proxy must reach. Prefix with `127.0.0.1:` for local-only. |
| Firewall | Published ports can bypass `ufw`. See [Firewall basics with ufw](../../systems/linux/firewall-basics-with-ufw.md#containers-bypass-ufw). |
| Updates | Rebuild to pick up new base-image security fixes: `docker compose build --pull && docker compose up -d`. |

## Cleaning up

```bash
docker system df                     # what is using disk space
docker image prune                   # remove dangling images
docker builder prune                 # remove build cache
docker container prune               # remove stopped containers
```

`docker system prune -a --volumes` removes every unused image and unused volume, including data in volumes that no container currently uses. Read what it will delete and avoid it on a machine with databases.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Container exits immediately | `docker compose logs web`. The process in `CMD` crashed or finished. |
| `permission denied` connecting to the Docker socket | Your user is not in the `docker` group, or the service is not running. Membership in that group is effectively root access, so grant it deliberately. |
| App cannot reach `localhost:5432` | Inside a container `localhost` is the container itself. Use the service name, for example `db`. |
| Page unreachable from the host | The app must bind `0.0.0.0` inside the container and the port must be published. |
| Files created by the container are owned by root | Run as a non-root user and match its user ID with the host user for bind mounts. |
| Changes to code do not appear | Rebuild the image, or bind-mount the source folder during development. |
| Build is slow every time | Check instruction order and `.dockerignore`. |
| Disk is full | `docker system df`, then the prune commands above. |

Related: [Dev Containers](../../ide/dev-containers-and-remote-development.md), [Logging and monitoring basics](../server-administration/logging-and-monitoring-basics.md). [Operations index](../README.md)
