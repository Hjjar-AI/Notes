# Editor and OS notes

Use only what matches the user's stated editor and OS. If they have not said, ask one short question only when it would change the advice. Ubuntu-family desktops (Ubuntu, Kubuntu) behave like other Linux distributions for everything here; KDE-specific points are marked.

## VS Code (any OS)

- **Extensions worth recommending:** GitHub Actions (workflow validation and run viewing), GitHub Pull Requests, EditorConfig for VS Code (VS Code does not apply `.editorconfig` by itself, as far as known), and the language extension for the project's scripts. Put them in a committed `.vscode/extensions.json`.
- **Commit only `extensions.json` and `tasks.json`.** Keep `settings.json` local because it tends to hold machine-specific paths. Use `.vscode/*` plus negations in `.gitignore`.
- **Tasks** can wrap the project's own integrity check and any local lint command, so the same check runs locally and in CI.
- **Git settings in VS Code:** `git.autofetch`, `git.pruneOnFetch`; turn `git.enableSmartCommit` off when the project values deliberate staging (smart commit stages everything when nothing is staged).
- **Watchers and search:** exclude build output, tool caches and CI output folders in `files.watcherExclude` and `search.exclude`, especially on large repos.
- **Hooks:** VS Code's Git UI runs repo hooks and shows failures as notifications. Hook output appears in the Git output panel.
- Workflow linters (actionlint) can run as a task using the same pinned version CI uses; if the project's installer script is runner-only, download the pinned release and verify its checksum manually.

## Linux (including Ubuntu and Kubuntu)

- **Case-sensitive filesystem:** files that differ only by case coexist locally, but still break clones on Windows and macOS defaults. Flag, but do not call it urgent for a Linux-only author.
- **Executable bits are honored:** a hook or script without `+x` will not run directly. `chmod +x` and commit the mode change (`git update-index --chmod=+x`).
- **File watching:** if VS Code reports it cannot watch for file changes, raise `fs.inotify.max_user_watches` through a file in `/etc/sysctl.d/` and reload with `sysctl --system`.
- **Credentials:** prefer `gh auth login` plus `gh auth setup-git`, or SSH keys loaded by an agent so pushes do not prompt every time. On KDE, a KDE-integrated ssh-askpass and KWallet can unlock keys at login; confirm the exact packages for the user's release before naming them.
- **SSH commit signing** (`gpg.format ssh`) avoids managing GPG keys and works with GitHub's signed-commit rules.
- **Packaging:** Snap-confined editors can behave differently with host tools and SSH agents; if the user reports odd PATH or agent problems, check how VS Code was installed.
- **Local Python tooling** usually works with the system `python3`; for pinned CI parity use a virtual environment.

## macOS

- Default filesystem is case-insensitive: case-only filename collisions break clones.
- Keychain integration for credentials; `gh auth setup-git` also works.
- Use `chmod +x` for hooks as on Linux.

## Windows

- Case-insensitive filesystem; path length limits (`core.longpaths`); line endings governed by `.gitattributes` (`* text=auto eol=lf` with `*.bat text eol=crlf` is a common pattern) rather than per-user `core.autocrlf`.
- Hooks need a shell available (Git for Windows ships one); executable bits are tracked in the index, not the filesystem (`git update-index --chmod=+x`).
- Projects with both POSIX and Windows scripts should test each path; do not assume the author uses Windows from the presence of a `.bat` or a `windows_*` script.
