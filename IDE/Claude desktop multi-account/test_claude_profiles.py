"""Exercise the CLI against disposable home directories and a fake Claude binary."""

import os
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

import claude_profiles as profiles


SCRIPT = Path(profiles.__file__).resolve()
PGREP = shutil.which("pgrep")
GIO = shutil.which("gio")
WIZARD_DEFAULTS = "\n" * 12


class ValidationTests(unittest.TestCase):
    def test_profile_names(self):
        for valid in ("work", "a", "client-2", "a" * 32):
            with self.subTest(valid=valid):
                self.assertEqual(profiles.validate_name(valid), valid)
        for invalid in ("", "Work", "a_b", "a/b", "default", "desktop", "3p", "a" * 33):
            with self.subTest(invalid=invalid), self.assertRaises(profiles.UserError):
                profiles.validate_name(invalid)

    def test_desktop_string_round_trip(self):
        value = '  A space, a quote ", a percent %, and a backslash \\  '
        self.assertEqual(profiles.entry_unescape(profiles.entry_escape(value)), value)

    def test_extra_args_cannot_override_isolation_or_carry_login_links(self):
        for value in ("--user-data-dir=/tmp/other", "--password-store basic", "--class another",
                      "--access-token private", "claude://auth/callback?code=private"):
            with self.subTest(value=value), self.assertRaises(profiles.UserError):
                profiles.parse_extra_args(value)
        self.assertEqual(profiles.parse_extra_args('--title "a b" ""'), ("--title", "a b", ""))


class CliTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.bin_path = self.root / "bin"
        self.bin_path.mkdir()
        self.binary = self.bin_path / "claude-desktop"
        self.binary.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        self.binary.chmod(0o755)
        (self.bin_path / "env").symlink_to(shutil.which("env"))
        if PGREP:
            (self.bin_path / "pgrep").symlink_to(PGREP)
        icon = self.home / "test icon.svg"
        icon.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>\n', encoding="utf-8")
        system_share = self.root / "share"
        applications = system_share / "applications"
        applications.mkdir(parents=True)
        (applications / profiles.DEFAULT_LAUNCHER).write_text(
            f"[Desktop Entry]\nIcon={icon}\n", encoding="utf-8"
        )
        self.env = {"HOME": str(self.home), "PATH": str(self.bin_path), "SHELL": "/bin/bash",
                    "XDG_CURRENT_DESKTOP": "GNOME", "XDG_SESSION_TYPE": "wayland",
                    "XDG_DATA_DIRS": str(system_share), "LC_ALL": "C.UTF-8"}
        self.applications = self.home / ".local" / "share" / "applications"
        self.launcher = self.applications / "claude-work.desktop"
        self.work_data = self.home / ".config" / "Claude-Work"
        self.work_code = self.home / ".claude-work"

    def cli(self, *args, input_text="", expected=0):
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), *args], env=self.env,
                                input=input_text, text=True, capture_output=True, timeout=15)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def create_work(self, *args):
        return self.cli("create", "--profile", "work", "--yes", *args)

    def test_bare_invocation_creates_a_new_profile_each_time(self):
        stock = self.home / ".config" / "Claude"
        stock.mkdir(parents=True)
        keep = stock / "keep"
        keep.write_text("original", encoding="utf-8")
        stock_code = self.home / ".claude"
        stock_code.mkdir()
        for name in ("work", "second"):
            with self.subTest(name=name):
                output = self.cli(input_text=name + "\n" + WIZARD_DEFAULTS + "y\n")
                self.assertIn("Profile name", output)
                self.assertIn("Apply these changes?", output)
                self.assertTrue((self.applications / f"claude-{name}.desktop").is_file())
        self.assertIn(f"--user-data-dir={self.work_data}", self.launcher.read_text(encoding="utf-8"))
        self.assertIn("--user-data-dir=" + str(self.home / ".config" / "Claude-Second"),
                      (self.applications / "claude-second.desktop").read_text(encoding="utf-8"))
        self.assertEqual(keep.read_text(encoding="utf-8"), "original")
        self.assertEqual(list(stock_code.iterdir()), [])

    def test_cancelled_and_closed_input_write_nothing(self):
        original = set(self.home.rglob("*"))
        declined = self.cli(input_text="work\n" + WIZARD_DEFAULTS + "n\n")
        self.assertIn("Cancelled", declined)
        closed = self.cli(input_text="work\n", expected=1)
        self.assertIn("Cancelled", closed)
        self.assertEqual(set(self.home.rglob("*")), original)

    def test_explicit_create_can_prompt_then_skip_confirmation(self):
        output = self.cli("create", "--yes", input_text="work\n" + WIZARD_DEFAULTS)
        self.assertIn("Profile name", output)
        self.assertNotIn("Apply these changes?", output)
        self.assertTrue(self.launcher.is_file())

    def test_help_and_validation_have_distinct_exit_statuses(self):
        output = self.cli("--help")
        self.assertIn("Run with no arguments", output)
        self.assertIn("doctor", output)
        self.assertNotIn("Profile name [", output)
        self.cli("unknown", expected=1)
        self.cli("create", "--profile", "default", "--yes", expected=1)
        self.binary.unlink()
        self.cli("create", "--profile", "work", "--yes", expected=2)

    def test_dry_runs_do_not_change_files_or_aliases(self):
        original = set(self.home.rglob("*"))
        preview = self.create_work("--dry-run", "--desktop-shortcut", "--write-alias")
        self.assertIn(str(self.launcher), preview)
        self.assertIn(str(self.home / ".bashrc"), preview)
        self.assertIn("X-Claude-Profile=work", preview)
        self.assertEqual(set(self.home.rglob("*")), original)
        self.create_work("--desktop-shortcut")
        current = {path: path.read_bytes() for path in self.home.rglob("*") if path.is_file()}
        self.cli("remove", "work", "--dry-run", "--purge")
        self.assertEqual({path: path.read_bytes() for path in self.home.rglob("*") if path.is_file()}, current)

    def test_refuses_external_symlink_stock_and_nonempty_directories(self):
        outside = self.root / "outside"
        outside.mkdir()
        path = self.home / "redirect"
        path.symlink_to(outside, target_is_directory=True)
        busy = self.home / "busy"
        busy.mkdir()
        (busy / "keep").touch()
        for directory in (outside / "data", path / "data", busy, self.home / ".config" / "Claude",
                          self.home / ".claude" / "inside", self.home / ".." / "data"):
            with self.subTest(directory=directory):
                self.cli("create", "--profile", "work", "--yes", "--user-data-dir", str(directory), expected=1)
                self.assertFalse(self.launcher.exists())
        self.assertEqual(list(outside.iterdir()), [])
        self.assertTrue((busy / "keep").exists())

    def test_refuses_shared_directories_and_unmanaged_launchers(self):
        self.create_work()
        self.cli("create", "--profile", "other", "--user-data-dir", str(self.work_data), "--yes", expected=1)
        self.cli("create", "--profile", "other", "--user-data-dir", str(self.work_data / "nested"), "--yes", expected=1)
        unmanaged = self.applications / "claude-other.desktop"
        unmanaged.write_text("[Desktop Entry]\nName=Other\n", encoding="utf-8")
        self.cli("create", "--profile", "other", "--yes", expected=1)
        self.cli("remove", "other", expected=1)
        self.assertEqual(unmanaged.read_text(encoding="utf-8"), "[Desktop Entry]\nName=Other\n")

    def test_identical_recreate_and_confirmed_overwrite(self):
        self.create_work("--desktop-shortcut")
        desktop = self.home / "Desktop" / "claude-work.desktop"
        before = self.launcher.read_text(encoding="utf-8")
        last_modified = self.launcher.stat().st_mtime_ns
        self.assertIn("already up to date", self.create_work())
        self.assertEqual(self.launcher.stat().st_mtime_ns, last_modified)
        declined = self.cli("create", "--profile", "work", "--name", "Work Copy", input_text="n\n")
        self.assertIn("+Name=Work Copy", declined)
        self.assertEqual(self.launcher.read_text(encoding="utf-8"), before)
        self.assertEqual(list(self.applications.glob("*.bak")), [])
        self.cli("create", "--profile", "work", "--name", "Work Copy", "--force")
        self.assertIn("Name=Work Copy", self.launcher.read_text(encoding="utf-8"))
        self.assertIn("Name=Work Copy", desktop.read_text(encoding="utf-8"))
        for folder in (self.applications, desktop.parent):
            backups = list(folder.glob("*.bak"))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_text(encoding="utf-8"), before)
        self.assertEqual(stat.S_IMODE(self.launcher.stat().st_mode), 0o755)
        self.assertEqual(stat.S_IMODE(self.work_data.stat().st_mode), 0o700)
        self.assertEqual(stat.S_IMODE(self.work_code.stat().st_mode), 0o700)

    def test_list_show_doctor_and_plain_remove(self):
        self.create_work("--desktop-shortcut")
        keep = self.work_data / "keep"
        keep.touch()
        mcp = self.work_data / profiles.MCP_FILE
        mcp.touch()
        copy = self.home / "Desktop" / "claude-work.desktop"
        self.assertIn("Data exists: yes", self.cli("list"))
        self.assertIn("X-Claude-Profile=work", self.cli("show", "work"))
        self.assertIn(str(mcp), self.cli("doctor", "work", "--no-color"))
        self.cli("remove", "work")
        self.assertFalse(self.launcher.exists())
        self.assertFalse(copy.exists())
        self.assertTrue(self.work_code.is_dir())
        self.assertTrue(keep.exists())
        self.create_work()
        self.assertTrue(keep.exists())

    @unittest.skipUnless(PGREP, "pgrep is required for safe purge")
    def test_purge_requires_the_exact_profile_name_and_preserves_link_targets(self):
        self.create_work()
        outside = self.root / "outside"
        outside.mkdir()
        (outside / "keep").touch()
        (self.work_data / "link").symlink_to(outside, target_is_directory=True)
        self.cli("remove", "work", "--purge", input_text="wrong\n", expected=1)
        self.assertTrue(self.launcher.exists())
        self.assertTrue(self.work_data.is_dir())
        self.cli("remove", "work", "--purge", input_text="work\n")
        self.assertFalse(self.launcher.exists())
        self.assertFalse(self.work_data.exists())
        self.assertFalse(self.work_code.exists())
        self.assertTrue((outside / "keep").exists())

    @unittest.skipUnless(PGREP, "pgrep is required for process status")
    def test_detects_running_profile_and_refuses_purge(self):
        self.binary.unlink()
        sleep = Path(shutil.which("sleep"))
        self.binary.symlink_to(sleep)
        self.create_work()
        # Bash supplies a safe fake process name while the sleeper keeps argv visible.
        sleeper = subprocess.Popen(["/bin/bash", "-c", 'exec -a "$1" "$2" 20', "bash",
                                    f"--user-data-dir={self.work_data}", str(sleep)], env=self.env)
        self.addCleanup(sleeper.wait, timeout=5)
        self.addCleanup(sleeper.terminate)
        deadline = time.monotonic() + 2
        while time.monotonic() < deadline:
            if "Running: yes" in self.cli("list"):
                break
        else:
            self.fail("The profile process was not detected")
        self.assertIn("Quit the profile", self.cli("remove", "work", "--purge", expected=1))
        self.assertTrue(self.work_data.is_dir())

    def test_alias_is_opt_in_and_only_updates_a_marked_block(self):
        rc = self.home / ".bashrc"
        rc.write_text("# existing config\n", encoding="utf-8")
        snippet = self.create_work("--alias")
        self.assertIn("alias claude-work=", snippet)
        self.assertEqual(rc.read_text(encoding="utf-8"), "# existing config\n")
        self.create_work("--write-alias")
        self.create_work("--write-alias")
        content = rc.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("# existing config\n"))
        self.assertEqual(content.count("alias claude-work="), 1)

    def test_launcher_options_and_opt_outs(self):
        output = self.create_work("--no-claude-code-isolation", "--password-store", "basic", "--wayland-hint", "no")
        text = self.launcher.read_text(encoding="utf-8")
        self.assertIn("weaker protection", output)
        self.assertIn("--password-store=basic", text)
        self.assertNotIn("CLAUDE_CONFIG_DIR=", text)
        self.assertNotIn("--ozone-platform-hint=auto", text)
        self.assertNotIn("MimeType=", text)
        self.assertFalse(self.work_code.exists())

    @unittest.skipUnless(GIO, "gio is unavailable for a real desktop Exec parsing check")
    def test_gio_passes_quoted_args_and_paths_to_fake_claude(self):
        binary = self.bin_path / 'clang space "%$\\`'
        binary.write_text('#!/bin/sh\nprintf "%s\\0" "$@" > "$HOME/received-args"\n'
                          'printf "%s" "$CLAUDE_CONFIG_DIR" > "$HOME/received-config"\n', encoding="utf-8")
        binary.chmod(0o755)
        data = self.home / 'Data مساحة "%$\\`'
        code = self.home / 'Code space "%$\\`'
        extra = ('--label=two words % " $ \\ `', " ", "")
        self.create_work("--binary", str(binary), "--user-data-dir", str(data), "--code-config-dir", str(code),
                         "--extra-args=" + " ".join(shlex.quote(arg) for arg in extra))
        result = subprocess.run([GIO, "launch", str(self.launcher)], env=self.env, cwd=self.home,
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        argv_file = self.home / "received-args"
        env_file = self.home / "received-config"
        deadline = time.monotonic() + 3
        while time.monotonic() < deadline and not (argv_file.exists() and env_file.exists()):
            time.sleep(0.02)
        expected = [f"--user-data-dir={data}", "--class=Claude-Work", "--ozone-platform-hint=auto", *extra]
        self.assertEqual(argv_file.read_bytes(), b"\0".join(os.fsencode(arg) for arg in expected) + b"\0")
        self.assertEqual(env_file.read_text(encoding="utf-8"), str(code))


if __name__ == "__main__":
    unittest.main()
