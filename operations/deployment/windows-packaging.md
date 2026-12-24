# Package a Python client for Windows

## Bundle what the client actually needs

Choose the intended Windows version, architecture, supported Python and dependencies. Build in an isolated packaging environment on a matching platform. Start with folder mode to make collected assets and native DLLs easy to inspect. Deliver the entire folder, its runtime files and license notices. Record the exact build environment and generated package checksum. [PyInstaller operating modes](https://pyinstaller.org/en/stable/operating-mode.html)

Locate the real entry point and the files it expects at runtime. A GUI may need fonts, native libraries and a first-run settings directory. A local web client may also need templates, static files, browser launch, port selection and server shutdown. Include explicit resource paths. Keep writable state in an application-owned data directory outside the executable and distribution folder.

## Build and verify a synthetic example

The commands below use Windows Command Prompt, assume a clean sample project with a pinned lock file, and use a fresh local build output. Install into this isolated environment.

```bat
py -m venv "%LOCALAPPDATA%\ExampleBuild\venv"
"%LOCALAPPDATA%\ExampleBuild\venv\Scripts\python.exe" -m pip install -r requirements-build.txt
"%LOCALAPPDATA%\ExampleBuild\venv\Scripts\python.exe" -m pip check
"%LOCALAPPDATA%\ExampleBuild\venv\Scripts\python.exe" -m PyInstaller --onedir --windowed --name ExampleApp main.py
```

Check the packaged program on each supported OS and architecture, using a clean account without a preinstalled Python. Start it from another working directory. Exercise a synthetic workflow, settings, localization, printing/export and shutdown. Confirm the program can find fonts and other resources. For a service-backed feature, document the separate live verification boundary.

Test single-file mode as its own artifact. It has a different resource/extraction lifecycle. Recheck startup, temporary-directory behavior, and preservation of settings across an update. Check the toolchain's documented minimum Windows version before targeting a legacy release. A documented experiment is a separate claim from compatibility.

Project sources include ShiftReport native Windows packaging, ShiftReport web client bundling, and Clinic executable bundles.

<a id="source-python-desktop-distribution-and-runtime-paths"></a>

<a id="source-python-desktop-distribution-and-runtime-paths--python-desktop---distribution-and-runtime-paths"></a>

## Python Desktop - Distribution and Runtime Paths

[Programming index](../../software-design/README.md) · [Arabic PDFs](../../design-and-documents/arabic-and-offline-pdf.md#source-arabic-pdf-layout-and-immutable-exports)

Extracted from the current standalone desktop and older Excel-companion guides. They are different products/workflows; an old launcher or workbook is not automatically current. These are reference procedures, not authorization to install dependencies, package or distribute software.

<a id="source-python-desktop-distribution-and-runtime-paths--choose-the-actual-target"></a>

### Choose the actual target

Record Windows/Linux version, interpreter version, x86/x64 architecture, Tk/native libraries and pinned dependencies. A 64-bit executable cannot run on 32-bit Windows. Resolving/downloading compatible wheels or parsing Python 3.8 grammar does not establish Windows 7 runtime support.

The source's legacy Windows recipe uses CPython 3.8.10 and PyInstaller 5.13.2, while that PyInstaller version's official requirements start at Windows 8. Retain Windows 7 as unverified compatibility work, not a certified or currently supported target. Older dependency pins are compatibility constraints, not a claim of current security support. Do not downgrade a modern working environment merely to copy the old guide. [PyInstaller 5.13.2 requirements](https://pyinstaller.org/en/v5.13.2/requirements.html).

Build in an authorized, durable environment for the selected platform; a normal Linux PyInstaller invocation is not a Windows cross-compiler. Use the venv's exact Python rather than depending on activation or a service's PATH. Check an existing environment before declaring dependencies missing; stop on missing binary wheels if compilation is not authorized.

<a id="source-python-desktop-distribution-and-runtime-paths--keep-source-and-resources-complete"></a>

### Keep source and resources complete

Copy all required modules, fonts and licenses, plus reviewed public resource files. Never collect the whole project directory just to avoid finding a missing resource; that can embed `.env`, credentials, joins, private records or backups.

For CustomTkinter, a folder bundle is the source's recommended baseline. Collect its theme/assets plus CA certificates, timezone data and required font faces. A recipient needs the **whole extracted folder**, not just the `.exe`. One-file mode extracts resources temporarily and has different startup/path behavior; keep it an independently verified choice. [CustomTkinter packaging](https://customtkinter.tomschimansky.com/documentation/packaging/), [PyInstaller runtime paths](https://pyinstaller.org/en/stable/runtime-information.html).

Typical reviewed PyInstaller choices include `--onedir`, `--windowed`, an explicit application entry point, separate `--distpath`/`--workpath`/`--specpath`, `--collect-all` for resource-bearing packages, and explicit font data. Existing spec files may override command options. Data-path separators and shell continuation differ by PyInstaller/shell version: old Windows cmd recipes use `;` and `^`, not PowerShell continuation; inspect the applicable version's syntax.

Packaging is separate from installer creation, desktop shortcuts and signing. A generated ZIP or EXE does not imply those features exist.

<a id="source-python-desktop-distribution-and-runtime-paths--resolve-paths-deliberately"></a>

### Resolve paths deliberately

| Path concept | Intended use |
| --- | --- |
| Module/resource path | Bundled immutable themes/fonts/CA/timezone assets |
| Executable directory | Optional adjacent config and user-selected relative paths if the app defines that policy |
| Explicit selected config directory | Relative paths owned by that config, independent of current working directory |
| User data directory | Writable encrypted workspace/preferences/receipts |
| Build/dist directory | Generated distribution, never live application records |

One-file temporary extraction is not the executable directory. Starting from another working directory should not silently select a new workspace. Discovering an adjacent config/join is not validation; ambiguity requires selection and candidate validation before replacing working settings.

Parse environment/config files as data using the app's actual supported syntax; do not execute `.env` as a shell program. Decide explicit overrides, quoting, interpolation and duplicate-key rejection. Do not invent an override name or assume all dotenv loaders share the same precedence.

<a id="source-python-desktop-distribution-and-runtime-paths--encrypted-state-and-identity"></a>

### Encrypted state and identity

A portable folder application is not necessarily a portable database. Windows DPAPI can depend on the original user profile, and a Linux wrapped-key design may require a separately retained passphrase/key file. Keep database plus required keys/profile material; use the app's reviewed encrypted export/restore for movement. Never delete/regenerate a missing key to bypass a decryption error.

Encoding is not encryption. Keep passwords out of saved UI/config/argv, use authenticated decryption errors, and never silently fall back to plaintext. Local PIN unlock and fresh network authorization are separate. A source-local instance lock can leave an empty file after exit; the held OS lock, not mere filename existence, controls ownership. Do not remove a held lock to start another instance.

Arabic display adapters must preserve logical Unicode, cursor/selection/wrapping/clipboard/Undo and saved text. Shaping is presentation-only; native password controls remain native. Tk behavior, real clipboard, fonts, viewer opening, signing and DPAPI each need platform verification.

<a id="source-python-desktop-distribution-and-runtime-paths--diagnose-and-update"></a>

### Diagnose and update

Use a separately named console diagnostic bundle to expose the actual exception and warning file, retaining the same resources/path configuration. Optional imports in PyInstaller warning output are not automatically failures. Check full-folder copying, package bitness, native DLL compatibility, fonts, CA data, clock and timezone data; never download random replacement DLLs or disable TLS validation.

Before replacing a distribution: close the app, make a verified encrypted backup, build/review current source under scope, validate on the intended target and a clean account without Python, then replace the whole application folder while preserving private config/workspace. Record source, interpreter/bitness, dependencies, OS and artifact hashes; exclude secrets.

A demo can verify selected startup/rendering behavior using synthetic state, while explicit demo PDF export still writes a file. It does not establish real onboarding, provider permissions, encrypted recovery or network publication. [Extraction source trail](../../library/guide-sources-and-checks.md#historical-project-extraction).

<!-- Original source metadata
---
title: Python Desktop - Distribution and Runtime Paths
---
-->

## Frozen server applications

- Stage only allowlisted source, templates and built frontend files. Exclude `.env`, databases, uploads, backups and tests.
- Keep configuration and data outside the application folder, and pass the configuration path on the command line.
- Starting the program must never create schemas or accounts, migrate, seed, restore or install anything.
- Include a build manifest with source commits and dependency versions. Without fully locked inputs this gives provenance, not byte-for-byte reproducibility.
- Linux bundles depend on the build system's native ABI. Name the libraries required and do not claim other distributions.

*From project documents supplied on 23 December 2026; not re-tested here.*

## Native Tk and CustomTkinter applications

Build on Windows with an isolated environment outside the source folder, and keep the folder (`--onedir`) form as the recommended output.

```bat
"%BUILD_PY%" -m PyInstaller ^
  --name MyApp --onedir --windowed --clean --noupx ^
  --collect-all customtkinter ^
  --collect-all certifi ^
  --collect-all tzdata ^
  --add-data "fonts;fonts" ^
  --add-data "assets;assets" ^
  desktop_gui.py
```

- Ship the whole folder with its font licenses. Send protected connection files and passwords separately.
- Test on each target Windows version and architecture, from an account without Python, including right-to-left text and PDF output.
- To diagnose a silent startup failure, build a second copy with `--console`, redirect its output to a file and read `warn-<name>.txt` in the work folder.
- Treat `--onefile` as a separate experiment: it unpacks on every start and needs its own checks.
- A portable program is not a portable database. Data protected with Windows DPAPI stays tied to the original profile; move it with an encrypted backup.
- An Excel front end can launch such a helper: a build script writes a new workbook and ZIP, never overwriting the original, with a hash manifest and build information. See [VBA extraction](../../tools/vba/README.md).

### A legacy Windows 7 pin set

Recorded for CPython 3.8.10, on top of the application's own requirements. It is a compatibility constraint, not current security support, and Windows 7 execution was not verified.

```text
pyinstaller==5.13.2
pyinstaller-hooks-contrib==2024.2
altgraph==0.17.4
packaging==24.2
pefile==2023.2.7
pywin32-ctypes==0.2.2
setuptools==68.2.2
wheel==0.45.1
olefile==0.47
importlib-metadata==8.5.0
zipp==3.20.2
```

The source also pinned `cryptography==42.0.7` for Windows 7 wheels. A frozen program's `--self-check <new-file.json>` option (time zones, encryption round trip, TLS certificates, no network) gives a target-machine receipt; record separately that the target was or was not verified.

*From project documents supplied on 23 December 2026; not re-tested here.*
