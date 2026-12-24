#!/usr/bin/env python3
"""Manage local launchers and data directories for Claude Desktop on Linux."""

import argparse
import difflib
import fcntl
import grp
import json
import os
import re
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterator, List, Optional, Sequence, Tuple
from urllib.parse import parse_qsl, urlsplit


PROFILE_NAME = re.compile(r"[a-z0-9-]{1,32}")
ICON_NAME = re.compile(r"[A-Za-z0-9_.+-]+")
EXEC_RESERVED = set(" \t\n\"'\\><~|&;$*?#()`")
PASSWORD_STORES = ("default", "basic", "gnome-libsecret", "kwallet5", "kwallet6")
WAYLAND_HINTS = ("auto", "yes", "no")
OWNER_FILE = ".claude-profiles-owner"
MCP_FILE = "claude_desktop_config.json"
DEFAULT_LAUNCHER = "com.anthropic.Claude.desktop"
DEFAULT_CLASSES = {"claude", "claude-desktop", "com.anthropic.claude"}
MANAGED_SWITCHES = {"user-data-dir", "class", "password-store", "ozone-platform-hint"}
CREDENTIAL_KEYS = {
    "access_token", "api_key", "auth", "auth_code", "authorization", "client_secret",
    "code", "cookie", "credential", "id_token", "key", "password", "refresh_token",
    "secret", "session_token", "token",
}


class UserError(Exception):
    """Report unsafe input, invalid arguments or an unconfirmed action."""


class SetupError(Exception):
    """Report an unavailable system dependency or resource."""


class Parser(argparse.ArgumentParser):
    """Use the CLI's exit status for invalid arguments."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        raise UserError(message)


@dataclass(frozen=True)
class Profile:
    """The setting values stored in one managed launcher."""

    name: str
    display_name: str
    icon: str
    binary: Path
    data_dir: Path
    code_dir: Optional[Path]
    window_class: str
    password_store: str
    wayland_hint: str
    extra_args: Tuple[str, ...]
    desktop_copy: Optional[Path]


def within(path: Path, parent: Path) -> bool:
    """Check whether an absolute path is equal to or inside another."""
    return path == parent or parent in path.parents


def overlaps(path: Path, other: Path) -> bool:
    """Check whether either directory could affect the other."""
    return within(path, other) or within(other, path)


@dataclass(frozen=True)
class Layout:
    """User paths and read-only system data roots for the current environment."""

    home: Path
    home_input: Path
    applications: Path
    config_home: Path
    cache_home: Path
    data_roots: Tuple[Path, ...]

    @classmethod
    def current(cls) -> "Layout":
        home_input = Path.home()
        home = home_input.resolve(strict=True)
        if not home.is_dir() or home == Path("/"):
            raise SetupError("Set HOME to your user home directory.")

        def xdg(key: str, fallback: str) -> Path:
            value = Path(os.environ.get(key, ""))
            value = value if value.is_absolute() else home / fallback
            if within(value, home_input):
                return home / value.relative_to(home_input)
            return value

        roots = os.environ.get("XDG_DATA_DIRS") or "/usr/local/share:/usr/share"
        data_home = xdg("XDG_DATA_HOME", ".local/share")
        data_roots = tuple(Path(root) for root in roots.split(":") if Path(root).is_absolute())
        return cls(home, home_input, data_home / "applications", xdg("XDG_CONFIG_HOME", ".config"),
                   xdg("XDG_CACHE_HOME", ".cache"), data_roots)

    def expand(self, value: str) -> Path:
        """Expand a leading home reference without running a shell."""
        if value == "~":
            return self.home
        if value.startswith("~/"):
            return self.home / value[2:]
        path = Path(value)
        if within(path, self.home_input):
            return self.home / path.relative_to(self.home_input)
        return path

    def managed(self, path: Path) -> Path:
        """Require a strict home descendant with no symlink or traversal component."""
        if not within(path, self.home) or path == self.home or ".." in path.parts:
            raise UserError(f"Path must be inside your home directory: {path}")
        relative = path.relative_to(self.home)
        current = self.home
        for index, name in enumerate(relative.parts):
            current /= name
            try:
                mode = current.lstat().st_mode
            except FileNotFoundError:
                break
            if stat.S_ISLNK(mode):
                raise UserError(f"Refusing a symbolic link in a managed path: {current}")
            if index < len(relative.parts) - 1 and not stat.S_ISDIR(mode):
                raise UserError(f"Expected a directory: {current}")
        return path

    def launcher(self, name: str) -> Path:
        """Return the canonical menu entry path for a validated profile name."""
        return self.managed(self.applications / launcher_filename(name))

    def stock_dirs(self) -> Tuple[Path, ...]:
        """List data and Code paths reserved for the installed app."""
        return tuple(root / name for root in {self.home / ".config", self.config_home}
                     for name in ("Claude", "Claude-3p", "claude", "claude-desktop", "com.anthropic.Claude")) + (
            self.home / ".claude", self.home / ".claude.json",
        )


def validate_name(name: str) -> str:
    """Accept lowercase ASCII profile names and protect installed launcher names."""
    if not PROFILE_NAME.fullmatch(name):
        raise UserError("Use 1–32 lowercase letters, digits or hyphens for the profile name.")
    if name in {"default", "desktop", "3p"}:
        raise UserError(f"The profile name {name!r} is reserved for the installed app.")
    return name


def launcher_filename(name: str) -> str:
    return f"claude-{name}.desktop"


def one_line(value: str, label: str) -> str:
    """Keep prompt values and desktop fields on a single line."""
    if not value.strip() or any(ord(char) < 32 or ord(char) == 127 for char in value):
        raise UserError(f"Enter a single nonempty line for {label}.")
    return value


def parse_extra_args(value: str) -> Tuple[str, ...]:
    """Parse shell-style input without expanding it, and reject credential arguments."""
    try:
        args = tuple(shlex.split(value))
    except ValueError:
        raise UserError("Check the quotes in the extra arguments.") from None
    validate_extra_args(args)
    return args


def validate_extra_args(args: Sequence[str]) -> None:
    """Reserve managed switches and keep recognizable login secrets out of launchers."""
    for arg in args:
        if any(ord(char) < 32 or ord(char) == 127 for char in arg):
            raise UserError("Keep control characters out of extra arguments.")
        switch = arg.lstrip("-").partition("=")[0].lower().replace("-", "_")
        if arg == "--" or (arg.startswith("-") and switch.replace("_", "-") in MANAGED_SWITCHES):
            raise UserError("Use the profile settings for switches that control isolation or the launcher.")
        sensitive = arg.startswith("-") or "=" in arg
        if ((sensitive and switch in CREDENTIAL_KEYS) or arg.lower().startswith(("sk-ant-", "bearer "))):
            raise UserError("Keep credentials and tokens out of extra arguments. Sign in within Claude Desktop.")
        if "://" in arg:
            try:
                url = urlsplit(arg.split("=", 1)[-1] if arg.startswith("-") and "=" in arg else arg)
            except ValueError:
                raise UserError("Check the URL in the extra arguments.") from None
            keys = {key.lower().replace("-", "_") for part in (url.query, url.fragment)
                    for key, _ in parse_qsl(part, keep_blank_values=True)}
            if url.scheme == "claude" or url.username or keys & CREDENTIAL_KEYS:
                raise UserError("Keep login links and credentials out of extra arguments.")


def entry_escape(value: str) -> str:
    """Escape a freedesktop string value, including any surrounding spaces."""
    escaped = value.replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n").replace("\r", "\\r")
    start = len(escaped) - len(escaped.lstrip(" "))
    rest = escaped[start:]
    end = len(rest) - len(rest.rstrip(" "))
    return "\\s" * start + rest.rstrip(" ") + "\\s" * end


def entry_unescape(value: str) -> str:
    replacements = {"s": " ", "n": "\n", "t": "\t", "r": "\r", "\\": "\\"}
    return re.sub(r"\\([sntr\\])", lambda match: replacements[match[1]], value)


def exec_quote(arg: str) -> str:
    """Quote an Exec argument before applying the desktop string escaping layer."""
    arg = arg.replace("%", "%%")
    if not arg or any(char in EXEC_RESERVED for char in arg):
        arg = '"' + re.sub(r'(["`$\\])', r"\\\1", arg) + '"'
    return arg


def session_type() -> str:
    return os.environ.get("XDG_SESSION_TYPE", "").lower()


def on_plasma() -> bool:
    desktops = os.environ.get("XDG_CURRENT_DESKTOP", "").lower().split(":")
    return bool({"kde", "plasma"}.intersection(desktops) or os.environ.get("KDE_FULL_SESSION") == "true")


def launch_arguments(profile: Profile, session: str) -> List[str]:
    """Build the exact argv shared by the desktop launcher and optional alias."""
    args = ["env", f"CLAUDE_CONFIG_DIR={profile.code_dir}"] if profile.code_dir else []
    args.extend((str(profile.binary), f"--user-data-dir={profile.data_dir}", f"--class={profile.window_class}"))
    if profile.wayland_hint == "yes" or (profile.wayland_hint == "auto" and session == "wayland"):
        args.append("--ozone-platform-hint=auto")
    if profile.password_store != "default":
        args.append(f"--password-store={profile.password_store}")
    args.extend(profile.extra_args)
    return args


def render_desktop(profile: Profile, session: str) -> str:
    """Render a launcher with profile metadata and no URL-handler registration."""
    fields = {
        "Type": "Application",
        "Name": profile.display_name,
        "Comment": f"Claude Desktop - {profile.name} profile",
        "Exec": " ".join(exec_quote(arg) for arg in launch_arguments(profile, session)) + " %U",
        "Icon": profile.icon,
        "Categories": "Utility;Network;",
        "StartupWMClass": profile.window_class,
        "StartupNotify": "true",
        "X-Claude-Profile": profile.name,
        "X-Claude-Binary": str(profile.binary),
        "X-Claude-UserDataDir": str(profile.data_dir),
        "X-Claude-CodeConfigDir": str(profile.code_dir or ""),
        "X-Claude-PasswordStore": profile.password_store,
        "X-Claude-WaylandHint": profile.wayland_hint,
        "X-Claude-ExtraArgs": json.dumps(profile.extra_args),
        "X-Claude-DesktopCopy": str(profile.desktop_copy or ""),
    }
    return "[Desktop Entry]\n" + "".join(f"{key}={entry_escape(value)}\n" for key, value in fields.items())


def read_entry(content: str) -> Dict[str, str]:
    """Read just the main group, without interpolation or field-code expansion."""
    fields = {}
    in_entry = False
    for line in content.split("\n"):
        line = line.strip(" \t\r")
        if line.startswith("[") and line.endswith("]"):
            if in_entry:
                break
            in_entry = line == "[Desktop Entry]"
        elif in_entry and line and not line.startswith("#"):
            key, equals, value = line.partition("=")
            if equals and key not in fields:
                fields[key] = entry_unescape(value)
    return fields


def load_profile(name: str, content: str, path: Path) -> Profile:
    """Recover settings from a matching managed menu entry."""
    fields = read_entry(content)
    if fields.get("X-Claude-Profile") != name:
        raise UserError(f"File is not a managed launcher for {name}: {path}")
    try:
        extra = json.loads(fields["X-Claude-ExtraArgs"])
        if not isinstance(extra, list) or not all(isinstance(arg, str) for arg in extra):
            raise ValueError
        password = fields["X-Claude-PasswordStore"]
        hint = fields["X-Claude-WaylandHint"]
        if password not in PASSWORD_STORES or hint not in WAYLAND_HINTS:
            raise ValueError
        validate_extra_args(extra)
        code = fields["X-Claude-CodeConfigDir"]
        desktop = fields["X-Claude-DesktopCopy"]
        return Profile(name, fields["Name"], fields["Icon"], Path(fields["X-Claude-Binary"]),
                       Path(fields["X-Claude-UserDataDir"]), Path(code) if code else None,
                       fields["StartupWMClass"], password, hint, tuple(extra), Path(desktop) if desktop else None)
    except (ValueError, KeyError, UserError):
        raise UserError(f"Invalid profile metadata in {path}. Restore the launcher from a known backup.") from None


def regular_text(layout: Layout, path: Path) -> Optional[str]:
    """Read a managed regular file and distinguish missing files from invalid paths."""
    layout.managed(path)
    try:
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW), encoding="utf-8", newline="") as handle:
            if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
                raise UserError(f"Expected a regular file: {path}")
            return handle.read()
    except FileNotFoundError:
        return None


def managed_profiles(layout: Layout) -> Iterator[Tuple[Path, Profile]]:
    """List profiles identified by both their filename and their desktop marker."""
    layout.managed(layout.applications)
    for path in sorted(layout.applications.glob("claude-*.desktop")):
        if path.is_symlink() or not path.is_file():
            continue
        name = path.name[len("claude-"):-len(".desktop")]
        try:
            validate_name(name)
        except UserError:
            continue
        content = regular_text(layout, path)
        if content is not None and read_entry(content).get("X-Claude-Profile") == name:
            yield path, load_profile(name, content, path)


def required_profile(layout: Layout, name: str) -> Tuple[Path, str, Profile]:
    path = layout.launcher(validate_name(name))
    content = regular_text(layout, path)
    if content is None:
        raise UserError(f"No launcher found for profile {name!r}.")
    return path, content, load_profile(name, content, path)


def run_tool(tool: str, *args: str) -> Optional[subprocess.CompletedProcess]:
    """Run an optional system utility without a shell or inherited terminal output."""
    executable = shutil.which(tool)
    if not executable:
        return None
    try:
        return subprocess.run([executable, *args], stdin=subprocess.DEVNULL, capture_output=True,
                              encoding="utf-8", errors="replace", timeout=8, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return None


def installed_icon(layout: Layout) -> str:
    """Read the packaged launcher's icon, with support for older package names."""
    roots = dict.fromkeys((Path("/usr/share"), *layout.data_roots))
    for root in roots:
        applications = root / "applications"
        candidates = [applications / DEFAULT_LAUNCHER, *sorted(applications.glob("claude*.desktop"))]
        for path in candidates:
            try:
                icon = read_entry(path.read_text(encoding="utf-8")).get("Icon")
            except (OSError, UnicodeError):
                continue
            if icon:
                return icon
    return "claude-desktop"


def validate_binary(layout: Layout, value: str) -> Path:
    """Resolve an executable reference, including the package's symlink in /usr/bin."""
    if not value:
        raise SetupError("Claude Desktop was not found. Install the package or use --binary.")
    binary = layout.expand(one_line(value, "the binary path"))
    if not binary.is_absolute() or not binary.is_file() or not os.access(binary, os.X_OK):
        raise UserError("Use --binary with an absolute path to an executable file.")
    resolved = binary.resolve(strict=True)
    if "=" in one_line(str(resolved), "the resolved binary path"):
        raise UserError("Choose a binary path without '=' so the desktop launcher can execute it.")
    return resolved


def validate_icon(layout: Layout, value: str) -> str:
    """Accept a theme icon name or a read-only absolute icon path."""
    icon = layout.expand(one_line(value, "the icon"))
    if icon.is_absolute():
        if not icon.is_file() or not os.access(icon, os.R_OK):
            raise UserError(f"Choose a readable icon file: {icon}")
        return one_line(str(icon.resolve(strict=True)), "the resolved icon path")
    if not ICON_NAME.fullmatch(value) or value in {".", ".."}:
        raise UserError("Enter an icon name or an absolute icon path.")
    return value


def desktop_directory(layout: Layout) -> Path:
    """Find the user's localized Desktop folder through XDG when available."""
    result = run_tool("xdg-user-dir", "DESKTOP")
    value = result.stdout.strip() if result and result.returncode == 0 else ""
    return layout.managed(layout.expand(value) if value else layout.home / "Desktop")


def ask(label: str, default: Optional[str] = None) -> str:
    """Prompt for one value with an optional default."""
    suffix = f" [{default}]" if default is not None else ""
    value = input(f"{label}{suffix}: ").strip()
    return value if value or default is None else default


def confirm(label: str, default: bool = False) -> bool:
    """Ask a yes/no question until the user supplies a valid response."""
    while True:
        answer = ask(label + (" (Y/n)" if default else " (y/N)")).lower()
        if answer in ("", "y", "yes", "n", "no"):
            return default if not answer else answer in ("y", "yes")
        print("Enter yes or no.")


def option(value: Optional[str], default: str, label: str, interactive: bool,
           choices: Sequence[str] = ()) -> str:
    """Use an explicit CLI value or prompt for a defaulted setting."""
    if value is not None:
        return value
    if not interactive:
        return default
    prompt = f"{label} ({'/'.join(choices)})" if choices else label
    while True:
        answer = ask(prompt, default)
        if not choices or answer in choices:
            return answer
        print(f"Choose one of {', '.join(choices)}.")


def gather_profile(layout: Layout, opts: argparse.Namespace, name: str,
                   previous: Optional[Profile]) -> Tuple[Profile, bool]:
    """Collect CLI inputs or interactive values, prefilling any existing profile."""
    interactive = opts.interactive or opts.profile is None
    title = name.capitalize()
    if interactive:
        print("Press Enter to accept each default. Sign in after launching the profile.")
    display = option(opts.name, previous.display_name if previous else f"Claude ({title})", "Shortcut name", interactive)
    icon = option(opts.icon, previous.icon if previous else installed_icon(layout), "Icon", interactive)
    found = shutil.which("claude-desktop") or ""
    binary = option(opts.binary, str(previous.binary) if previous else found, "Claude binary path", interactive)
    data = option(opts.user_data_dir, str(previous.data_dir) if previous else str(layout.home / ".config" / f"Claude-{title}"),
                  "User-data directory", interactive)
    code_enabled = opts.code_isolation
    if code_enabled is None:
        default_enabled = opts.code_config_dir is not None or previous is None or previous.code_dir is not None
        code_enabled = confirm("Use a separate Claude Code config directory?", default_enabled) if interactive else default_enabled
    code = None
    if code_enabled:
        code_default = str(previous.code_dir) if previous and previous.code_dir else str(layout.home / f".claude-{name}")
        code = layout.managed(layout.expand(option(opts.code_config_dir, code_default, "Claude Code directory", interactive)))
    elif opts.code_config_dir is not None:
        raise UserError("Enable Claude Code isolation to use a custom Code config directory.")
    window = option(opts.window_class, previous.window_class if previous else f"Claude-{title}", "Window class", interactive)
    password = option(opts.password_store, previous.password_store if previous else "default", "Password store", interactive, PASSWORD_STORES)
    wayland = option(opts.wayland_hint, previous.wayland_hint if previous else "auto", "Wayland hint", interactive, WAYLAND_HINTS)
    extra_default = " ".join(shlex.quote(arg) for arg in previous.extra_args) if previous else ""
    extra = parse_extra_args(option(opts.extra_args, extra_default, "Extra arguments (omit credentials)", interactive))
    desktop = previous.desktop_copy if previous else None
    if opts.desktop_shortcut is not None:
        desktop = desktop_directory(layout) / launcher_filename(name) if opts.desktop_shortcut else None
    elif interactive:
        if confirm("Also add a Desktop shortcut?", desktop is not None):
            desktop = desktop or desktop_directory(layout) / launcher_filename(name)
        else:
            desktop = None
    alias = opts.alias or opts.write_alias or (interactive and confirm("Print a shell alias?"))
    return Profile(name, one_line(display, "the shortcut name"), validate_icon(layout, icon),
                   validate_binary(layout, binary), layout.managed(layout.expand(data)), code,
                   one_line(window, "the window class"), password, wayland, extra, desktop), alias


def ensure_directory(layout: Layout, path: Path) -> None:
    """Create missing components with private permissions."""
    layout.managed(path)
    parent = layout.home
    for part in path.relative_to(layout.home).parts:
        parent /= part
        try:
            parent.mkdir(mode=0o700)
        except FileExistsError:
            if not stat.S_ISDIR(parent.lstat().st_mode):
                raise UserError(f"Expected a directory: {parent}") from None


def path_mode(path: Path) -> Optional[int]:
    try:
        return stat.S_IMODE(path.lstat().st_mode)
    except FileNotFoundError:
        return None


def atomic_text(layout: Layout, path: Path, content: str, mode: int, *, create_only: bool = False) -> None:
    """Replace a managed file only after its full new contents have been written."""
    layout.managed(path)
    if path.parent != layout.home:
        ensure_directory(layout, path.parent)
    fd, temporary = tempfile.mkstemp(prefix=".claude-profiles-", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(content)
            handle.flush()
            os.fchmod(handle.fileno(), mode)
            os.fsync(handle.fileno())
        layout.managed(path)
        if create_only:
            try:
                os.link(temporary, path)
            except FileExistsError:
                raise UserError(f"File appeared during the operation. Check it before retrying: {path}") from None
        else:
            os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


@contextmanager
def home_lock(layout: Layout, dry_run: bool) -> Iterator[None]:
    """Serialize concurrent writes by this utility without creating a lock file."""
    if dry_run:
        yield
        return
    fd = os.open(layout.home, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


def profile_directories(profile: Profile) -> Iterator[Tuple[str, Path]]:
    yield "desktop", profile.data_dir
    if profile.code_dir is not None:
        yield "code", profile.code_dir


def owner_text(name: str, role: str) -> str:
    return f"{name} {role}\n"


def check_directory(layout: Layout, path: Path, name: str, role: str, purge: bool = False) -> bool:
    """Require a protected, empty or correctly owned directory before changing it."""
    layout.managed(path)
    stock = layout.stock_dirs()
    protected = (*stock, *(item.resolve() for item in stock), layout.applications,
                 layout.home / "Desktop", layout.home / ".bashrc", layout.home / ".zshrc")
    if any(overlaps(path, item) for item in protected):
        raise UserError(f"Profile data directory overlaps a reserved path: {path}")
    for parent in path.parents:
        if parent == layout.home:
            break
        marker = parent / OWNER_FILE
        if marker.exists() or marker.is_symlink():
            raise UserError(f"Profile directories cannot be nested: {path}")
    if not path.exists():
        return False
    if not path.is_dir() or path.stat().st_uid != os.getuid():
        raise UserError(f"Choose a directory that you own: {path}")
    owner = regular_text(layout, path / OWNER_FILE)
    if owner != owner_text(name, role):
        if purge or owner is not None or any(path.iterdir()):
            raise UserError(f"Choose an empty directory or one already managed by this profile: {path}")
        return False
    return True


def claim_directory(layout: Layout, path: Path, name: str, role: str) -> None:
    if not check_directory(layout, path, name, role):
        ensure_directory(layout, path)
        atomic_text(layout, path / OWNER_FILE, owner_text(name, role), 0o600, create_only=True)
    if path_mode(path) != 0o700:
        layout.managed(path).chmod(0o700)


def verify_desktop_copy(layout: Layout, path: Path, name: str) -> Optional[str]:
    if path.name != launcher_filename(name) or path == layout.launcher(name):
        raise UserError(f"Invalid Desktop copy path: {path}")
    content = regular_text(layout, path)
    if content is not None and read_entry(content).get("X-Claude-Profile") != name:
        raise UserError(f"Desktop shortcut already exists and is not managed by this profile: {path}")
    return content


def backup_target(path: Path) -> Path:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    target = path.with_name(f"{path.name}.{timestamp}.bak")
    while target.exists() or target.is_symlink():
        target = target.with_name(f"{target.stem}-1.bak")
    return target


@dataclass(frozen=True)
class LauncherWrite:
    path: Path
    content: str
    before: Optional[str]
    backup: Optional[Path]

    @classmethod
    def plan(cls, path: Path, content: str, before: Optional[str]) -> Optional["LauncherWrite"]:
        if content == before and path_mode(path) == 0o755:
            return None
        return cls(path, content, before, backup_target(path) if before is not None and before != content else None)

    def apply(self, layout: Layout) -> None:
        if regular_text(layout, self.path) != self.before:
            raise UserError(f"Launcher changed during the operation. Run create again: {self.path}")
        if self.backup is not None:
            atomic_text(layout, self.backup, self.before or "", 0o600, create_only=True)
        if self.content != self.before:
            atomic_text(layout, self.path, self.content, 0o755, create_only=self.before is None)
        elif path_mode(self.path) != 0o755:
            layout.managed(self.path).chmod(0o755)


def alias_line(profile: Profile) -> str:
    command = " ".join(shlex.quote(arg) for arg in launch_arguments(profile, session_type()))
    return f"alias claude-{profile.name}={shlex.quote(command)}"


def alias_update(previous: str, profile: Profile) -> str:
    """Replace a complete profile-specific alias block or append a new one."""
    start = f"# >>> claude-profiles: {profile.name} >>>"
    end = f"# <<< claude-profiles: {profile.name} <<<"
    match = re.compile(rf"(?m)^{re.escape(start)}\r?\n.*?^{re.escape(end)}(?:\r?\n|\Z)", re.DOTALL)
    block = f"{start}\n{alias_line(profile)}\n{end}\n"
    starts = list(re.finditer(rf"(?m)^{re.escape(start)}\r?$", previous))
    ends = list(re.finditer(rf"(?m)^{re.escape(end)}\r?$", previous))
    if not starts and not ends:
        prefix = previous + ("\n" if previous and not previous.endswith("\n") else "")
        return prefix + block
    if len(starts) != 1 or len(ends) != 1 or not match.search(previous):
        raise UserError("The shell alias markers are incomplete. Correct the marked block and retry.")
    return match.sub(lambda _: block, previous, count=1)


def show_paths(path: Path, profile: Profile) -> None:
    print(f"Launcher: {path}")
    print(f"User data: {profile.data_dir}")
    print(f"Claude Code: {profile.code_dir or 'use the app default'}")
    if profile.desktop_copy:
        print(f"Desktop copy: {profile.desktop_copy}")


def warn(message: str, no_color: bool) -> None:
    label = "\033[33mWARN\033[0m" if sys.stdout.isatty() and not no_color else "WARN"
    print(f"{label} {message}")


def desktop_refresh(layout: Layout, no_color: bool) -> None:
    """Refresh user-level launcher caches when the relevant tools are available."""
    result = run_tool("update-desktop-database", str(layout.applications))
    if result is not None and result.returncode != 0:
        warn("Could not refresh the desktop database. Your launcher file is still available.", no_color)
    if on_plasma():
        try:
            layout.managed(layout.cache_home)
        except UserError:
            warn("The KDE cache path is outside the managed home paths. Refresh it from Plasma if needed.", no_color)
            return
        command = "kbuildsycoca6" if shutil.which("kbuildsycoca6") else "kbuildsycoca5"
        result = run_tool(command)
        if result is not None and result.returncode != 0:
            warn("Could not refresh the Plasma menu cache. Refresh it from Plasma if needed.", no_color)


def create(layout: Layout, opts: argparse.Namespace) -> int:
    name = validate_name(opts.profile if opts.profile is not None else ask("Profile name"))
    with home_lock(layout, opts.dry_run):
        return create_profile(layout, opts, name)


def plan_data_directories(layout: Layout, profile: Profile) -> List[Tuple[str, Path]]:
    """Validate disjoint, owned paths and identify the directories to create or secure."""
    directories = list(profile_directories(profile))
    if profile.code_dir and overlaps(profile.data_dir, profile.code_dir):
        raise UserError("Choose separate, non-nested directories for desktop data and Claude Code.")
    if profile.desktop_copy and any(overlaps(path, profile.desktop_copy.parent) for _, path in directories):
        raise UserError("Choose profile data directories outside the Desktop shortcut directory.")
    if profile.window_class.lower() in DEFAULT_CLASSES:
        raise UserError("Choose a window class distinct from the installed Claude launcher.")
    for _, other in managed_profiles(layout):
        if other.name == profile.name:
            continue
        if other.window_class.lower() == profile.window_class.lower():
            raise UserError(f"Window class is already used by profile {other.name!r}.")
        for _, directory in directories:
            if any(overlaps(directory, existing) for _, existing in profile_directories(other)):
                raise UserError(f"Directory overlaps data used by profile {other.name!r}: {directory}")
    directory_changes = []
    for role, directory in directories:
        owned = check_directory(layout, directory, profile.name, role)
        if not owned or path_mode(directory) != 0o700:
            directory_changes.append((role, directory))
    return directory_changes


def create_profile(layout: Layout, opts: argparse.Namespace, name: str) -> int:
    """Preview and apply one creation or update while holding the user lock."""
    path = layout.launcher(name)
    if any((root / "applications" / path.name).exists() for root in layout.data_roots):
        raise UserError(f"Profile launcher would shadow a system desktop entry: {path.name}")
    before = regular_text(layout, path)
    previous = load_profile(name, before, path) if before is not None else None
    profile, print_alias = gather_profile(layout, opts, name, previous)
    directory_changes = plan_data_directories(layout, profile)
    removed_copy = None
    copy_before = None
    if profile.desktop_copy:
        copy_before = verify_desktop_copy(layout, profile.desktop_copy, name)
    if previous and previous.desktop_copy and previous.desktop_copy != profile.desktop_copy:
        if verify_desktop_copy(layout, previous.desktop_copy, name) is not None:
            removed_copy = previous.desktop_copy
    text = render_desktop(profile, session_type())
    menu_write = LauncherWrite.plan(path, text, before)
    copy_write = LauncherWrite.plan(profile.desktop_copy, text, copy_before) if profile.desktop_copy else None
    writes = [write for write in (copy_write, menu_write) if write is not None]
    rc_path = None
    rc_before = None
    rc_after = None
    if opts.write_alias:
        shell = opts.alias_shell or Path(os.environ.get("SHELL", "bash")).name
        if shell not in ("bash", "zsh"):
            raise UserError("Use --alias-shell bash or --alias-shell zsh to write an alias.")
        rc_path = layout.home / f".{shell}rc"
        rc_before = regular_text(layout, rc_path)
        rc_after = alias_update(rc_before or "", profile)
        if rc_before == rc_after:
            rc_path = None

    print(f"\n{profile.display_name} ({name})")
    show_paths(path, profile)
    print(f"Window class: {profile.window_class}")
    print(f"Password store: {profile.password_store}")
    for role, directory in directory_changes:
        verb = "Create" if not directory.exists() else "Prepare"
        print(f"{verb} {role} directory (0700): {directory}")
        if not (directory / OWNER_FILE).exists():
            print(f"Write ownership marker (0600): {directory / OWNER_FILE}")
    for write in writes:
        if write.backup:
            print(f"Back up {write.path} to {write.backup}")
        print(f"{'Update' if write.before is not None else 'Write'} launcher (0755): {write.path}")
    if before is not None and before != text:
        diff = difflib.unified_diff(before.splitlines(), text.splitlines(), fromfile="current", tofile="proposed", lineterm="")
        print("\n".join(diff))
    elif opts.dry_run and writes:
        print(text, end="")
    if removed_copy:
        print(f"Remove the previous Desktop copy: {removed_copy}")
    if print_alias:
        print(alias_line(profile))
    if rc_path:
        print(f"Write a marked alias block in {rc_path}")
    if previous:
        retained = {directory for _, directory in profile_directories(previous)} - {
            directory for _, directory in profile_directories(profile)
        }
        for directory in sorted(retained):
            print(f"Keep former profile data: {directory}")
    creation_notes(profile, opts.no_color)

    if not (writes or directory_changes or removed_copy or rc_path):
        print("Profile is already up to date.")
        return 0
    if opts.dry_run:
        if copy_write and shutil.which("gio"):
            print(f"Try to mark the Desktop copy trusted: {copy_write.path}")
        if writes or removed_copy:
            print("Refresh the user desktop entry caches if the tools are available.")
        print("Dry run completed. No files were changed.")
        return 0
    if before is not None and (writes or removed_copy):
        accepted = opts.force or confirm("Update the existing profile?")
    else:
        accepted = opts.yes or confirm("Apply these changes?")
    if not accepted:
        print("Cancelled.")
        return 0

    for role, directory in directory_changes:
        claim_directory(layout, directory, name, role)
    if removed_copy:
        if verify_desktop_copy(layout, removed_copy, name) is not None:
            layout.managed(removed_copy).unlink()
    for write in writes:
        write.apply(layout)
    if rc_path and rc_after is not None:
        if regular_text(layout, rc_path) != rc_before:
            raise UserError(f"Shell file changed during the operation. Run create again: {rc_path}")
        mode = path_mode(rc_path)
        atomic_text(layout, rc_path, rc_after, 0o600 if mode is None else mode, create_only=rc_before is None)
    if copy_write:
        result = run_tool("gio", "set", str(copy_write.path), "metadata::trusted", "true")
        if result is None or result.returncode != 0:
            warn("If your file manager prompts, mark the Desktop shortcut trusted before launching it.", opts.no_color)
    if writes or removed_copy:
        desktop_refresh(layout, opts.no_color)
    print(f"Ready to launch: {path}")
    if on_plasma():
        print('To pin it, right-click the shortcut in the app launcher and choose "Pin to Task Manager".')
    return 0


def creation_notes(profile: Profile, no_color: bool) -> None:
    if profile.password_store == "basic":
        warn("The basic password store offers weaker protection than the system keyring.", no_color)
    if session_type() == "wayland" or profile.wayland_hint == "yes":
        warn("Native Wayland may group profiles under one taskbar icon. Check grouping on your desktop.", no_color)
    if profile.code_dir:
        print("Check whether the Desktop Code tab honors CLAUDE_CONFIG_DIR on this build.")
    print("Sign-in callbacks go to the app that owns claude://. Check the account in each window after sign-in.")
    warn("Test Cowork with two profiles before relying on it.", no_color)


def running(profile: Profile) -> Optional[bool]:
    """Verify exact argv boundaries and the executable for current-user pgrep candidates."""
    # pgrep returns only PIDs. Never display raw process arguments or environment values.
    result = run_tool("pgrep", "-f", "-u", str(os.getuid()), "--", "user-data-dir")
    if result is None or result.returncode not in (0, 1):
        return None
    expected = os.fsencode(profile.data_dir)
    binary = profile.binary.resolve()
    inaccessible = False
    for pid in result.stdout.split():
        if not pid.isascii() or not pid.isdecimal():
            continue
        proc = Path("/proc") / pid
        try:
            argv = (proc / "cmdline").read_bytes().split(b"\0")
            has_dir = b"--user-data-dir=" + expected in argv
            has_dir = has_dir or any(arg == b"--user-data-dir" and value == expected for arg, value in zip(argv, argv[1:]))
            if not has_dir:
                continue
            exe = (proc / "exe").resolve(strict=True)
            if exe == binary or any(arg.startswith(b"/") and Path(os.fsdecode(arg)).resolve() == binary for arg in argv[:2]):
                return True
        except (FileNotFoundError, ProcessLookupError):
            continue
        except PermissionError:
            inaccessible = True
    return None if inaccessible else False


def list_profiles(layout: Layout, opts: argparse.Namespace) -> int:
    profiles = list(managed_profiles(layout))
    if not profiles:
        print("No managed profiles. Run claude_profiles.py to create one.")
    for path, profile in profiles:
        state = running(profile)
        print(f"\n{profile.name} — {profile.display_name}")
        show_paths(path, profile)
        exists = layout.managed(profile.data_dir).is_dir()
        print(f"Data exists: {'yes' if exists else 'no'}")
        print(f"Running: {'unknown' if state is None else ('yes' if state else 'no')}")
    return 0


def show_profile(layout: Layout, opts: argparse.Namespace) -> int:
    path, content, profile = required_profile(layout, opts.profile)
    show_paths(path, profile)
    print()
    print(content, end="" if content.endswith("\n") else "\n")
    return 0


def check_mounts(path: Path) -> None:
    """Avoid recursing into mounted filesystems during purge, including bind mounts."""
    for line in Path("/proc/self/mountinfo").read_text(encoding="utf-8", errors="surrogateescape").splitlines():
        mount_field = line.split(" ", 5)[4]
        name = re.sub(r"\\([0-7]{3})", lambda match: chr(int(match[1], 8)), mount_field)
        if within(Path(name), path):
            raise UserError(f"A filesystem is mounted in the profile directory: {name}")


def purge_directory(layout: Layout, path: Path, name: str, role: str) -> None:
    """Keep the ownership marker until the contents have been removed for safe retries."""
    if not check_directory(layout, path, name, role, purge=True):
        return
    check_mounts(path)
    marker = path / OWNER_FILE
    for item in path.iterdir():
        if item == marker:
            continue
        if stat.S_ISDIR(item.lstat().st_mode):
            shutil.rmtree(item)
        else:
            item.unlink()
    layout.managed(marker).unlink()
    try:
        layout.managed(path).rmdir()
    except OSError:
        if path.is_dir() and not marker.exists():
            atomic_text(layout, marker, owner_text(name, role), 0o600, create_only=True)
        raise


def remove(layout: Layout, opts: argparse.Namespace) -> int:
    """Remove only owned launcher files and, after explicit confirmation, owned data."""
    with home_lock(layout, opts.dry_run):
        path, before, profile = required_profile(layout, opts.profile)
        copy = profile.desktop_copy
        if copy and verify_desktop_copy(layout, copy, profile.name) is None:
            copy = None
        directories = []
        if opts.purge:
            state = running(profile)
            if not opts.dry_run and state is not False:
                if state:
                    raise UserError("Quit the profile before purging its data.")
                raise SetupError("Could not verify whether the profile is running. Check that pgrep and /proc are available.")
            if not shutil.rmtree.avoids_symlink_attacks:
                raise SetupError("This Python installation cannot safely purge directories.")
            others = [other for _, other in managed_profiles(layout) if other.name != profile.name]
            for role, directory in profile_directories(profile):
                if check_directory(layout, directory, profile.name, role, purge=True):
                    if any(overlaps(directory, existing) for other in others for _, existing in profile_directories(other)):
                        raise UserError(f"Another profile uses this directory: {directory}")
                    check_mounts(directory)
                    directories.append((role, directory))
        print(f"Remove launcher: {path}")
        if copy:
            print(f"Remove Desktop copy: {copy}")
        if opts.purge:
            for _, directory in directories:
                print(f"Permanently remove profile data: {directory}")
            if opts.dry_run and state is not False:
                print("Purge requires confirming that the profile has stopped.")
        else:
            print("Keep the profile data and Claude Code configuration.")
        if opts.dry_run:
            print("Dry run completed. No files were changed.")
            return 0
        if opts.purge and input(f"Type {profile.name!r} to confirm permanent deletion: ") != profile.name:
            raise UserError("Profile name did not match. Nothing was removed.")
        if opts.purge and running(profile) is not False:
            raise UserError("Quit the profile and verify it has stopped before purging.")
        if regular_text(layout, path) != before:
            raise UserError(f"Launcher changed during the operation. Run remove again: {path}")
        for role, directory in directories:
            purge_directory(layout, directory, profile.name, role)
        if copy and verify_desktop_copy(layout, copy, profile.name) is not None:
            layout.managed(copy).unlink()
        layout.managed(path).unlink()
        desktop_refresh(layout, opts.no_color)
    return 0


def installed_package(name: str) -> Optional[str]:
    result = run_tool("dpkg-query", "-W", "-f=${db:Status-Status}\t${Version}", name)
    if not result or result.returncode != 0:
        return None
    status, _, version = result.stdout.partition("\t")
    return version.strip() if status == "installed" else None


def icon_location(layout: Layout, icon: str) -> Optional[Path]:
    """Look for the icon in standard user and system theme directories."""
    path = Path(icon)
    if path.is_absolute():
        return path if path.is_file() and os.access(path, os.R_OK) else None
    if not ICON_NAME.fullmatch(icon):
        return None
    roots = (layout.applications.parent, *layout.data_roots, Path("/usr/share"))
    themes = (layout.home / ".icons", *(root / "icons" for root in roots))
    filenames = [icon] if path.suffix in (".png", ".svg", ".xpm") else [icon + ext for ext in (".png", ".svg", ".xpm")]
    for filename in filenames:
        for root in roots:
            candidate = root / "pixmaps" / filename
            if candidate.is_file():
                return candidate
        for theme in themes:
            if (theme / filename).is_file():
                return theme / filename
            candidate = next((candidate for candidate in theme.glob(f"*/*/*/{filename}") if candidate.is_file()), None)
            if candidate:
                return candidate
    return None


def doctor(layout: Layout, opts: argparse.Namespace) -> int:
    """Report environment and profile diagnostics without launching Claude or changing settings."""
    failures = 0

    def report(status: str, label: str, message: str) -> None:
        nonlocal failures
        failures += status == "FAIL"
        if sys.stdout.isatty() and not opts.no_color:
            color = {"OK": "32", "WARN": "33", "FAIL": "31"}[status]
            status = f"\033[{color}m{status}\033[0m"
        print(f"{status} {label}: {message}")

    if opts.profile:
        _, _, profile = required_profile(layout, opts.profile)
        profiles = [profile]
    else:
        profiles = [profile for _, profile in managed_profiles(layout)]
    binary = str(profiles[0].binary) if opts.profile else shutil.which("claude-desktop")
    version = installed_package("claude-desktop")
    if binary and Path(binary).is_file() and os.access(binary, os.X_OK):
        package = f" (apt package {version})" if version else ""
        report("OK", "Binary", binary + package)
    else:
        report("FAIL", "Binary", "Executable unavailable. Install Claude Desktop or update the profile with --binary.")
    icon = profiles[0].icon if opts.profile else installed_icon(layout)
    location = icon_location(layout, icon)
    report("OK" if location else "WARN", "Icon", str(location) if location else f"{icon!r} was not found in standard paths. Try --icon with a file.")
    session = session_type()
    desktop = os.environ.get("XDG_CURRENT_DESKTOP") or os.environ.get("DESKTOP_SESSION") or "unknown desktop"
    if session == "x11":
        report("OK", "Session", f"X11 on {desktop}")
    elif session == "wayland":
        report("WARN", "Session", f"Wayland on {desktop}. Check whether app IDs let your panel group profiles separately.")
    else:
        report("WARN", "Session", f"{session or 'Unknown'} on {desktop}. Run from a desktop session for grouping diagnostics.")

    gnome = bool(installed_package("gnome-keyring") or shutil.which("gnome-keyring-daemon"))
    kwallet_packages = ("libkf6wallet-bin", "libkf5wallet-bin", "kwalletmanager", "kwalletmanager5")
    kwallet = any(installed_package(package) for package in kwallet_packages) or bool(
        shutil.which("kwalletd6") or shutil.which("kwalletd5")
    )
    dbus = run_tool("gdbus", "call", "--session", "--dest", "org.freedesktop.DBus", "--object-path",
                    "/org/freedesktop/DBus", "--method", "org.freedesktop.DBus.ListNames")
    services = dbus.stdout if dbus and dbus.returncode == 0 else ""
    if on_plasma() and gnome and kwallet:
        report("WARN", "Keyring", "KDE Wallet and GNOME Keyring are both installed on Plasma and can conflict. Check which keyring Claude is using.")
    elif on_plasma() and (kwallet or "org.kde.kwalletd" in services):
        if "org.kde.kwalletd" in services:
            report("OK", "Keyring", "KDE Wallet is running. Check that your wallet is unlocked if sign-in does not persist.")
        else:
            report("WARN", "Keyring", "KDE Wallet is installed. Open and unlock it if sign-in does not persist.")
    elif "org.freedesktop.secrets" in services:
        report("OK", "Keyring", "A Secret Service provider is running. Check that it is unlocked if sign-in does not persist.")
    elif gnome:
        report("WARN", "Keyring", "GNOME Keyring is installed. Check that it is running and unlocked.")
    else:
        report("WARN", "Keyring", "No active keyring was detected. Check your desktop's keyring setup if sign-in does not persist.")

    try:
        group = grp.getgrnam("kvm")
        member = group.gr_gid in {*os.getgroups(), os.getgid(), os.getegid()}
    except KeyError:
        member = False
    kvm = Path("/dev/kvm")
    access = kvm.exists() and os.access(kvm, os.R_OK | os.W_OK)
    group_status = "in the kvm group" if member else "outside the kvm group in this session"
    if access:
        report("OK", "KVM", f"/dev/kvm is accessible ({group_status}).")
    else:
        report("WARN", "KVM", f"/dev/kvm is inaccessible ({group_status}). For Cowork, check hardware virtualization and group permissions.")
    handler = run_tool("xdg-mime", "query", "default", "x-scheme-handler/claude")
    if handler and handler.returncode == 0 and handler.stdout.strip():
        report("OK", "claude://", f"{handler.stdout.strip()} receives sign-in callbacks.")
    else:
        report("WARN", "claude://", "Could not identify a handler. Check the installed Claude launcher and xdg-mime.")

    stock_configs = [directory / MCP_FILE for directory in layout.stock_dirs() if directory.is_dir()]
    found = [str(config) for config in stock_configs if config.is_file()]
    if not opts.profile or found:
        report("OK" if found else "WARN", "Installed app MCP", ", ".join(sorted(set(found))) if found else
               "No MCP file found in the default directories. Check Claude Desktop settings after configuring MCP.")
    for profile in profiles:
        prefix = profile.name
        if not opts.profile:
            label = f"{prefix} launcher"
            executable = profile.binary.is_file() and os.access(profile.binary, os.X_OK)
            report("OK" if executable else "FAIL", label, str(profile.binary) if executable else "Update the profile with --binary.")
            location = icon_location(layout, profile.icon)
            report("OK" if location else "WARN", f"{prefix} icon", str(location) if location else "Try --icon with a readable file.")
        data = layout.managed(profile.data_dir)
        candidates = [data / MCP_FILE, data.with_name(data.name + "-3p") / MCP_FILE]
        found = [str(config) for config in candidates if config.is_file()]
        report("OK" if found else "WARN", f"{prefix} MCP", ", ".join(found) if found else
               f"No MCP file found at {candidates[0]} or {candidates[1]}. Check the profile's settings after configuring MCP.")
        state = running(profile)
        message = "Running." if state else "Stopped. Launch the shortcut to verify its session."
        if state is None:
            message = "Could not check the process. Make sure pgrep and /proc are available."
        report("WARN" if state is None else "OK", f"{prefix} process", message)
    return 2 if failures else 0


def add_no_color(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--no-color", action="store_true", default=argparse.SUPPRESS, help="Use plain status output.")


def make_parser() -> Parser:
    parser = Parser(description=__doc__, epilog="Run with no arguments to create a profile interactively.", allow_abbrev=False)
    add_no_color(parser)
    commands = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")
    new = commands.add_parser("create", help="Create or update a profile.", allow_abbrev=False)
    listing = commands.add_parser("list", help="List managed profiles and their process status.", allow_abbrev=False)
    show = commands.add_parser("show", help="Show a profile's paths and launcher.", allow_abbrev=False)
    delete = commands.add_parser("remove", help="Remove a profile's shortcuts.", allow_abbrev=False)
    diagnostics = commands.add_parser("doctor", help="Run read-only setup and profile checks.", allow_abbrev=False)
    for command in (new, listing, show, delete, diagnostics):
        add_no_color(command)
    show.add_argument("profile", help="Name of a managed profile.")
    delete.add_argument("profile", help="Name of a managed profile.")
    diagnostics.add_argument("profile", nargs="?", help="Inspect just this profile and the environment.")
    delete.add_argument("--purge", action="store_true", help="Permanently remove this profile's owned data after confirmation.")
    for command in (new, delete):
        command.add_argument("--dry-run", action="store_true", help="Preview file and directory changes without applying them.")
    new.add_argument("--profile", help="Lowercase profile name, 1–32 letters, digits or hyphens.")
    new.add_argument("--name", help="Display name for the shortcut.")
    new.add_argument("--icon", help="Theme icon name or absolute icon path.")
    new.add_argument("--binary", help="Absolute executable path. Defaults to claude-desktop on PATH.")
    new.add_argument("--user-data-dir", help="Directory for this profile under your home.")
    new.add_argument("--claude-code-config-dir", "--code-config-dir", dest="code_config_dir",
                     help="Directory for this profile's Claude Code configuration under your home.")
    code = new.add_mutually_exclusive_group()
    code.add_argument("--no-claude-code-isolation", dest="code_isolation", action="store_false", default=None,
                      help="Leave CLAUDE_CONFIG_DIR unchanged in the launcher.")
    code.add_argument("--claude-code-isolation", dest="code_isolation", action="store_true", help="Set a separate CLAUDE_CONFIG_DIR.")
    new.add_argument("--window-class", help="Window class and StartupWMClass value.")
    new.add_argument("--password-store", choices=PASSWORD_STORES, help="Override the system keyring choice for this profile.")
    new.add_argument("--wayland-hint", choices=WAYLAND_HINTS, help="When to append --ozone-platform-hint=auto.")
    new.add_argument("--extra-args", help="Extra nonsecret arguments, parsed with shell-style quoting and without shell expansion.")
    desktop = new.add_mutually_exclusive_group()
    desktop.add_argument("--desktop-shortcut", dest="desktop_shortcut", action="store_true", default=None,
                         help="Also copy the launcher to your Desktop folder.")
    desktop.add_argument("--no-desktop-shortcut", dest="desktop_shortcut", action="store_false",
                         help="Skip or remove the managed Desktop copy.")
    new.add_argument("--alias", action="store_true", help="Print a shell alias for the profile.")
    new.add_argument("--write-alias", action="store_true", help="Also write a marked alias block in .bashrc or .zshrc.")
    new.add_argument("--alias-shell", choices=("bash", "zsh"), help="Shell file to use with --write-alias. Defaults to your login shell.")
    new.add_argument("--interactive", action="store_true", help="Prompt for any values omitted from flags.")
    new.add_argument("--yes", action="store_true", help="Skip the initial creation confirmation.")
    new.add_argument("--force", action="store_true", help="Skip confirmation when updating an existing launcher.")
    new.set_defaults(handler=create)
    listing.set_defaults(handler=list_profiles)
    show.set_defaults(handler=show_profile)
    delete.set_defaults(handler=remove)
    diagnostics.set_defaults(handler=doctor)
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Dispatch the CLI, treating a bare invocation as an interactive creation."""
    arguments = list(sys.argv[1:] if argv is None else argv)
    try:
        opts = make_parser().parse_args(arguments or ["create"])
        opts.no_color = getattr(opts, "no_color", False)
        return opts.handler(Layout.current(), opts)
    except (EOFError, KeyboardInterrupt):
        print("\nCancelled while waiting for input.", file=sys.stderr)
        return 1
    except UserError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    except (SetupError, OSError, UnicodeError, RuntimeError) as error:
        print(f"Environment error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
