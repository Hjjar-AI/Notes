# Dev Containers and remote development

- [Choose an approach](#choose-an-approach)
- [Dev Containers](#dev-containers)
- [Remote over SSH](#remote-over-ssh)
- [WSL on Windows](#wsl-on-windows)
- [Troubleshooting](#troubleshooting)

VS Code can run its editor window locally while the files, terminal, language servers and debugger run somewhere else. This keeps a project's toolchain out of your workstation and makes a setup repeatable.

## Choose an approach

| Situation | Use |
| --- | --- |
| The project needs exact tool versions and several people or machines must match | Dev Container |
| A stronger Linux machine or server holds the code and runs the build | Remote over SSH |
| You are on Windows and want a real Linux toolchain locally | WSL |
| The machine is old, 32-bit or short on RAM | Remote over SSH to another machine. Container engines need a 64-bit system, and each container adds memory use. |

## Dev Containers

A dev container is a Docker container described by `.devcontainer/devcontainer.json` in the repository. Requirements: a working container engine (Docker Engine or Docker Desktop) and the Dev Containers extension.

```json
{
  "name": "python-app",
  "image": "mcr.microsoft.com/devcontainers/python:3.12",
  "features": {
    "ghcr.io/devcontainers/features/git:1": {}
  },
  "forwardPorts": [8000],
  "postCreateCommand": "pip install -r requirements.txt",
  "customizations": {
    "vscode": {
      "extensions": ["ms-python.python", "charliermarsh.ruff"]
    }
  },
  "remoteUser": "vscode"
}
```

Open the folder, then run **Dev Containers: Reopen in Container**. VS Code builds or pulls the image, runs `postCreateCommand` once, and attaches.

Useful properties:

| Property | Purpose |
| --- | --- |
| `image` or `build.dockerfile` | Start from a published image or your own Dockerfile |
| `features` | Add tools such as Git, Node or the GitHub CLI without writing Dockerfile steps |
| `forwardPorts` | Make container ports reachable from your browser |
| `postCreateCommand` | Install dependencies after the container is created |
| `mounts` | Mount extra host folders. Keep host secrets out of the container unless a task needs them. |
| `dockerComposeFile` and `service` | Develop inside one service of a multi-container stack. See [Docker and Compose essentials](../operations/deployment/docker-and-compose-essentials.md). |
| `remoteUser` | Run as a non-root user so created files keep sensible ownership |

Notes:

- Files in your project are bind-mounted, so edits persist. Packages installed in the container but not recorded in the repository vanish when the container is rebuilt. Put dependencies in `requirements.txt`, `package.json` or the Dockerfile.
- Rebuild after changing the Dockerfile or `devcontainer.json`: **Dev Containers: Rebuild Container**.
- Commit `.devcontainer/` so the environment is reviewed like code. Never put a token in it; use environment variables supplied at run time.

## Remote over SSH

Install the Remote - SSH extension, then use **Remote-SSH: Connect to Host**. Define hosts once in `~/.ssh/config`:

```sshconfig
Host buildbox
    HostName 192.0.2.10
    User dev
    IdentityFile ~/.ssh/id_ed25519
    ServerAliveInterval 30
```

`192.0.2.10` is a documentation address; substitute the real host. Key creation, hardening and port forwarding are covered in [SSH on Ubuntu](../systems/linux/ssh-on-ubuntu.md).

The VS Code server is installed under the remote user's home directory on first connect, so that machine needs outbound network access to download it, or an offline copy prepared by you. Extensions install on the remote side separately from your local ones.

## WSL on Windows

Run `wsl --install` in an elevated PowerShell (Windows 10 version 2004 and later, or Windows 11), then open a WSL folder with the **WSL** extension or by running `code .` inside the distribution. Keep projects inside the Linux file system (`~/projects`), not under `/mnt/c`, because file operations across that boundary are much slower and watchers can miss changes.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Container will not build | Read the **Dev Containers** output log. Check the base image tag exists and the engine is running. |
| Permission errors on files created in the container | Use a non-root `remoteUser` and align user IDs with the host user, or run `chown` once. |
| Port forwarded but page does not load | The app must listen on `0.0.0.0` inside the container, not only `127.0.0.1`. |
| Git cannot authenticate inside a container | Forward your SSH agent or use a credential helper; do not copy private keys into the image. |
| Remote-SSH stays on "Setting up SSH Host" | Verify the remote can reach the download host, has enough disk space, and that `ssh buildbox` works in a plain terminal first. |

Related: [settings, tasks and launch](vscode-settings-tasks-and-launch.md), [Linux command line cheat sheet](../systems/linux/linux-command-line-cheat-sheet.md). [IDE index](README.md)
