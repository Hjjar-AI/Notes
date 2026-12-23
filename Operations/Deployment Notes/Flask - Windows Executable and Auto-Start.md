---
title: Flask - Windows Executable and Auto-Start
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Flask - Windows Executable and Auto-Start

This guide will walk you through turning your Flask web application into a **single Windows `.exe` file** that:

- Runs as a proper production server (no development server).
- Opens automatically in the user’s default browser.
- Starts **one minute after the user logs in** (configurable).
- Uses a **working directory chosen during installation** (or passed as an argument).
- Requires **no Python installation** on the target machine.

By the end, you’ll have a professional‑looking desktop‑like application built entirely with Python and web technologies.

---

## 📦 What You’ll Need

- A working Flask application (your own code).
- Windows 10 or 11 (development and target).
- Python 3.8+ installed on the development machine.
- Basic familiarity with the command line.

---

## 🧱 Step 1: Prepare Your Flask App for Production

Flask’s built‑in development server is **not suitable for distribution**. It’s single‑threaded, not robust, and shows debug warnings. Instead, we’ll use **Waitress**, a pure‑Python production WSGI server.

**Install Waitress** in your development environment:

```bash
pip install waitress
```

**Make sure your Flask app can be imported as a module.** For example, if your main file is `app.py` with:

```python
from flask import Flask
app = Flask(__name__)

@app.route('/')
def index():
    return "Hello, world!"
```

Then later, in the launcher, you will do `from app import app`.

If your app uses relative paths for templates, static files, or data, we’ll handle that later (see Section 6).

---

## 🚀 Step 2: Create the Launcher Script

Create a new Python file named `launcher.py` in the same directory as your Flask app. This script will:

1. Accept a **working directory** as a command‑line argument.
2. Change the current working directory to that folder.
3. Start the Waitress server.
4. Automatically open the user’s browser after a short delay.

Here is the complete code with comments:

```python
# launcher.py
import argparse
import os
import sys
import threading
import webbrowser

# Import Waitress and your Flask app
from waitress import serve
from app import app          # <-- change 'app' to your actual module and Flask instance

def open_browser(port):
    """Open the default web browser pointing to our local server."""
    webbrowser.open(f"http://127.0.0.1:{port}")

def main():
    parser = argparse.ArgumentParser(description="Run Flask app with Waitress.")
    parser.add_argument(
        "workdir",
        nargs="?",                                   # optional – can also be set by installer
        default=os.getcwd(),                         # default to current folder if not given
        help="Working directory for the application (where data will be stored)."
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8080,
        help="Port to run the server on (default: 8080)."
    )
    args = parser.parse_args()

    # 1. Change to the user‑selected working directory
    try:
        os.chdir(args.workdir)
    except FileNotFoundError:
        print(f"Error: working directory '{args.workdir}' does not exist.")
        sys.exit(1)
    except PermissionError:
        print(f"Error: no permission to access '{args.workdir}'.")
        sys.exit(1)

    # 2. Open the browser after a short delay (let the server start first)
    threading.Timer(1.5, open_browser, args=(args.port,)).start()

    # 3. Start the production server
    print(f"Starting Flask app on http://127.0.0.1:{args.port}")
    print(f"Working directory: {os.getcwd()}")
    serve(app, host="127.0.0.1", port=args.port)

if __name__ == "__main__":
    main()
```

**Notes:**

- The `workdir` argument is optional. If you will always pass it (e.g., from a scheduled task or shortcut), you can make it required by removing `nargs="?"` and `default=...`.
- The browser opens only after the server is ready (1.5 seconds is usually enough).
- The server binds to `127.0.0.1` – it is **only accessible locally**, which is perfect for a desktop‑style app. No external network needed.

---

## 📦 Step 3: Bundle Everything into a Single `.exe` with PyInstaller

[PyInstaller](https://pyinstaller.org/) analyses your Python code and packages it, along with all dependencies, into one executable file.

### 3.1 Install PyInstaller

```bash
pip install pyinstaller
```

### 3.2 Run PyInstaller

Open a terminal (Command Prompt or PowerShell) in your project directory, then execute:

```bash
pyinstaller --onefile --add-data "templates;templates" --add-data "static;static" launcher.py
```

**Explanation of flags:**

- `--onefile` : Produce a single `.exe` (it will unpack to a temp folder at runtime).
- `--add-data "source;destination"` : Include non‑Python files/folders that your Flask app needs.  
  - On **Windows**, use `;` to separate source and destination.  
  - On **macOS/Linux**, use `:` (e.g., `"templates:templates"`).  
  - You can repeat `--add-data` for every folder/file: `config.json`, `uploads`, etc.  
  - The destination is where those files will be placed inside the bundle.  
    - Use `"templates;templates"` to keep them in the same relative location.

**Example with multiple data folders:**

```bash
pyinstaller --onefile \
    --add-data "templates;templates" \
    --add-data "static;static" \
    --add-data "config.json;." \
    launcher.py
```

> **If your app uses a database (e.g., SQLite),** you do **not** need to bundle the database file itself; instead, let the app create it inside the working directory at runtime (because the working directory is set before the app starts).

### 3.3 Locate the Executable

After PyInstaller finishes, you will find the executable in the `dist` folder:

```
dist/
  launcher.exe
```

You can test it right away by double‑clicking (or running from the command line) with a working directory argument:

```bash
dist\launcher.exe "C:\Users\YourName\Documents\MyAppData"
```

The browser should open automatically, showing your Flask app, and any files created by the app will appear in that chosen folder.

---

## ⏰ Step 4: Set Up Automatic Start After Boot (with 1‑Minute Delay)

Now we’ll configure Windows Task Scheduler to run your `.exe` **one minute after the user logs on**.

### 4.1 Open Task Scheduler

1. Press **Win + R**, type `taskschd.msc`, and press Enter.
2. In the right‑hand panel, click **Create Task…** (not “Create Basic Task”).

### 4.2 General Tab

- **Name:** `My Flask App` (or any name you like).
- **Description:** Optional.
- **Security options:**  
  - Choose **“Run only when user is logged on”** – this is essential because we need the browser to appear in the user’s session.  
  - **Do not** tick “Run whether user is logged on or not” unless you plan to run it as a service without a UI (not what we want).

### 4.3 Triggers Tab

1. Click **New…**.
2. Begin the task: **At log on**.
3. In the same dialog, under **Advanced settings**, tick **“Delay task for:”** and set it to **1 minute** (or any other delay you like).
4. Click **OK**.

### 4.4 Actions Tab

1. Click **New…**.
2. Action: **Start a program**.
3. Program/script: Click **Browse…** and select your `launcher.exe` (e.g., `C:\MyApp\launcher.exe`).
4. Add arguments (optional but recommended):  
   ```
   "C:\Users\YourName\Documents\MyAppData"
   ```
   Replace with the **actual working directory** you want the app to use.  
   If you leave it empty, the app will use the folder where the `.exe` is located (or the default from the script).
5. Click **OK**.

### 4.5 Conditions Tab

- **Untick** anything that could prevent the task from starting, especially:  
  - “Start the task only if the computer is on AC power”  
  - “Stop if the computer switches to battery power”

### 4.6 Settings Tab

- Ensure **“Allow task to be run on demand”** is ticked.
- You can leave other settings as default.

### 4.7 Save the Task

Click **OK**. You will be prompted for your Windows password (since the task runs with your user account). Enter it and finish.

### 4.8 Test

- **Log off** and log back on.  
- Wait 1 minute – the Flask server should start, and the browser should open automatically.  
- Check the working directory to confirm that files are being created there (if your app writes anything).

> **To test without waiting**, you can right‑click the task in Task Scheduler and select **Run**. The server and browser should start immediately (the delay only applies to the trigger, not to manual runs).

---

## 🛠️ Step 5: (Optional) Build an Installer with Inno Setup to Let the User Choose Working Directory

If you want to distribute your app to non‑technical users, you should create a proper **installer** that:

- Installs the `launcher.exe` and any necessary files to `Program Files`.
- Asks the user **where to store data** (working directory) during installation.
- Automatically creates the scheduled task with the correct settings.

[Inno Setup](https://jrsoftware.org/isinfo.php) is a free, powerful installer builder. Below is a complete example script.

### 5.1 Install Inno Setup

Download and install Inno Setup from [jrsoftware.org](https://jrsoftware.org/isdl.php).

### 5.2 Create the Inno Setup Script

Create a new text file named `installer.iss` and paste the following (adjust names and paths as needed):

```iss
; installer.iss
#define MyAppName "My Flask App"
#define MyAppVersion "1.0"
#define MyAppExeName "launcher.exe"

[Setup]
AppId={{B3E2F5A1-8C4D-4F6E-9A2B-7D0E5F1C3A9B}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
OutputDir=installer
OutputBaseFilename=MyFlaskAppSetup
Compression=lzma
SolidCompression=yes
; Require admin because we install to Program Files
PrivilegesRequired=admin

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Files]
; The main executable (built with PyInstaller)
Source: "dist\launcher.exe"; DestDir: "{app}"; Flags: ignoreversion
; Any other files/folders you want to install (optional)
; Source: "config.json"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{group}\Uninstall {#MyAppName}"; Filename: "{uninstallexe}"

[Code]
var
  DataDirPage: TInputDirWizardPage;

procedure InitializeWizard;
begin
  { Create a custom wizard page to ask for the data directory }
  DataDirPage := CreateInputDirPage(
    wpSelectDir,
    'Choose Data Folder',
    'Where should the application store its data?',
    'Select a folder where the app can save files (e.g., database, uploads).',
    False,
    'MyAppData'
  );
  DataDirPage.Add('');
  { Set default to user's Documents\MyAppData }
  DataDirPage.Values[0] := ExpandConstant('{userdocs}\MyAppData');
end;

procedure CurStepChanged(CurStep: TSetupStep);
var
  AppPath, DataDir, PSCommand: String;
  ResultCode: Integer;
begin
  if CurStep = ssPostInstall then
  begin
    AppPath := ExpandConstant('{app}\{#MyAppExeName}');
    DataDir := DataDirPage.Values[0];

    { Create a scheduled task using PowerShell }
    PSCommand :=
      '$action = New-ScheduledTaskAction -Execute ''' + AppPath + ''' -Argument ''' + DataDir + '''; ' +
      '$trigger = New-ScheduledTaskTrigger -AtLogOn -Delay (New-TimeSpan -Minutes 1); ' +
      '$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive; ' +
      '$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries; ' +
      'Register-ScheduledTask -TaskName ''MyFlaskApp'' -Action $action -Trigger $trigger -Principal $principal -Settings $settings -Force';

    Exec('powershell.exe',
         '-ExecutionPolicy Bypass -Command "' + PSCommand + '"',
         '', SW_HIDE, ewWaitUntilTerminated, ResultCode);

    if ResultCode <> 0 then
      MsgBox('Failed to create scheduled task. You can set it up manually.', mbError, MB_OK);
  end;
end;
```

### 5.3 Compile the Installer

1. Open Inno Setup Compiler.
2. Open your `installer.iss` file.
3. Click **Compile** (or press F9).
4. The installer will be created in the `installer` subfolder (e.g., `MyFlaskAppSetup.exe`).

When the user runs the installer:

- They choose the installation folder (usually `Program Files\My Flask App`).
- They are asked to select a **data folder** (working directory).
- After installation, the scheduled task is automatically created with a 1‑minute delay.
- The app will run on next logon.

---

## 🔍 Step 6: Handling Paths Inside the Bundled App

When PyInstaller bundles your app, the working directory and file locations can be different from when you run from source. This is especially important if your Flask app needs to locate templates, static files, or read bundled configuration files.

### 6.1 Use `sys._MEIPASS` for Bundled Resources

PyInstaller extracts all bundled files (like `templates`, `static`) to a temporary folder. In your Flask app, you should set the `template_folder` and `static_folder` to point there when frozen.

**Example modification to your Flask app initialization:**

```python
import sys
import os

def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller."""
    if hasattr(sys, '_MEIPASS'):
        # Running as a PyInstaller bundle
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

app = Flask(__name__,
            template_folder=resource_path('templates'),
            static_folder=resource_path('static'))
```

### 6.2 Use the Working Directory for User Data

The `launcher.py` script already changes the working directory to the user‑selected folder. Therefore, in your Flask code, **any relative file paths** (e.g., `open('data.db', 'w')`, `os.makedirs('uploads')`) will resolve inside that working directory.

**Best practice:** Use `os.getcwd()` or just relative paths, and avoid relying on the location of the `.exe`.

---

## 🎯 Step 7: Final Testing Checklist

Before distributing, run through this checklist:

- [ ] `launcher.exe` runs standalone (double‑click) and opens the browser.
- [ ] It uses the correct working directory when passed as an argument.
- [ ] The scheduled task triggers correctly after logon + 1 minute delay.
- [ ] All templates/static files load correctly (no 404s).
- [ ] Any file creation/writes happen in the chosen working directory.
- [ ] The server shuts down when the browser window is closed?  
      *(Note: Waitress does not stop when the browser closes. If you need that, you can add a shutdown mechanism – see below.)*

---

## 💡 Additional Tips & Customizations

### Hide the Console Window

If you don’t want a black command prompt window to appear when the app starts, rebuild with the `--noconsole` flag:

```bash
pyinstaller --onefile --noconsole --add-data "templates;templates" --add-data "static;static" launcher.py
```

On Windows, this produces a GUI‑subsystem executable, so no console is shown. The browser still opens normally.

### Stopping the Server When the Browser Closes

By default, the server keeps running even if the user closes the browser. If you want the app to exit when the browser is closed, you can implement a simple watchdog:

```python
# Inside launcher.py, after starting the server
import time
while True:
    time.sleep(5)
    # Check if any browser window is still open (requires psutil)
    # ... or simply close after a certain time of inactivity
```

However, for most desktop‑like apps, leaving the server running in the background is fine; the user can stop it by killing the process or logging off.

### Changing the Port

If port 8080 is already in use, the server will fail to start. You can:

- Use a random free port by passing `--port 0` to Waitress, then use the actual port for the browser.  
- Or pre‑define a less common port (e.g., 8765).

To use port 0 and still open the browser correctly:

```python
from waitress import serve
import socket

# Find a free port
with socket.socket() as s:
    s.bind(('', 0))
    port = s.getsockname()[1]

# Open browser with that port
threading.Timer(1.5, open_browser, args=(port,)).start()
serve(app, host='127.0.0.1', port=port)
```

### Adding a Tray Icon or Native Window

If you later decide you want a native desktop window instead of a browser tab, you can wrap the app with [pywebview](https://pywebview.flowrl.com/) (similar to Electron). That change is minimal: replace the `webbrowser.open` with `webview.create_window` and call `webview.start()`.

---

## 🧹 Troubleshooting Common Issues

| Problem | Likely Cause | Solution |
|---------|--------------|----------|
| **“ModuleNotFoundError: No module named ‘app’”** | The import in `launcher.py` is wrong, or PyInstaller didn’t include your Flask module. | Make sure `launcher.py` can import your app when run normally. When using PyInstaller, ensure your main script is in the same folder and your app is importable. |
| **Template / static files not found** | PyInstaller did not include them, or the paths are wrong. | Use `--add-data` correctly, and in your Flask app, use `resource_path()` (see Section 6). |
| **Browser doesn’t open** | The timer fired too early, or `webbrowser` failed. | Increase the delay to 3 seconds. Ensure the server is actually running by checking the console. |
| **Server starts, but site can’t be reached** | Wrong port or host binding. | Make sure you are using `127.0.0.1` and the correct port. Check firewall? (No firewall issue for localhost.) |
| **Scheduled task doesn’t run** | Task is disabled or wrong user context. | Check Task Scheduler’s “Last Run Result” for error codes. Make sure “Run only when user is logged on” is selected. |

---

## 🏁 Summary

You now have a complete, production‑ready process for turning a Flask web app into a Windows desktop‑like executable that:

- Starts automatically one minute after login.
- Opens in the user’s browser.
- Uses a user‑selected working directory.
- Runs without requiring Python to be installed.

All the tools used (Waitress, PyInstaller, Inno Setup, Task Scheduler) are free and widely used. This approach gives you the flexibility of web technologies with the convenience of a native desktop application.

# 🐍 Ultimate Guide: Converting Python Apps to EXE and Running Them at Windows Startup

This comprehensive guide covers everything you need to know about packaging your Python application into a standalone Windows executable (`.exe`) and configuring it to run automatically when Windows starts. Whether you're creating a GUI tool, a background service, or a simple automation script, this guide provides step‑by‑step instructions, best practices, and troubleshooting tips.

---

## Table of Contents

1. [Part 1: Converting Python to EXE](#part-1-converting-python-to-exe)
   - 1.1 Overview of Packaging Tools
   - 1.2 Using PyInstaller (Command Line)
       - Installation
       - Basic Usage
       - Common Options Explained
       - Handling Data Files and Resources
       - Advanced Configuration with Spec Files
       - Troubleshooting PyInstaller
   - 1.3 Using auto-py-to-exe (Graphical Interface)
   - 1.4 Alternative Tools: cx_Freeze and Nuitka
   - 1.5 Optimizing and Reducing EXE Size
   - 1.6 Dealing with Antivirus False Positives
   - 1.7 Testing Your EXE

2. [Part 2: Running Your App at Windows Startup](#part-2-running-your-app-at-windows-startup)
   - 2.1 Overview of Startup Methods
   - 2.2 Method 1: Startup Folder
   - 2.3 Method 2: Task Scheduler
   - 2.4 Method 3: Windows Registry
   - 2.5 Method 4: Windows Service (Advanced)
   - 2.6 Choosing the Right Method
   - 2.7 Important Considerations for Startup Scripts

3. [Combined Workflow: From Script to Auto‑Starting EXE](#combined-workflow-from-script-to-auto-starting-exe)

4. [Additional Tips and Best Practices](#additional-tips-and-best-practices)

5. [Conclusion](#conclusion)

---

## Part 1: Converting Python to EXE

### 1.1 Overview of Packaging Tools

Several tools can convert Python scripts into standalone executables. The most popular are:

| Tool | Best For | Difficulty | Key Features |
|------|----------|------------|--------------|
| **PyInstaller** | General use, beginners | Easy | Supports one‑file mode, cross‑platform, auto‑detects dependencies |
| **auto-py-to-exe** | Users who prefer a GUI | Easy | A web‑based GUI front‑end for PyInstaller |
| **cx_Freeze** | Complex projects needing fine control | Medium | Uses `setup.py`, can create MSI installers |
| **Nuitka** | Performance & security | Hard | Compiles Python to C++ then to machine code |

**Recommendation**: Start with **PyInstaller**. It is the most widely used, well‑documented, and works out‑of‑the‑box for most applications.

### 1.2 Using PyInstaller (Command Line)

#### Installation

Open a terminal (Command Prompt, PowerShell, or Windows Terminal) and run:

```bash
pip install pyinstaller
```

**💡 Pro Tip**: Always work inside a **Python virtual environment** to avoid packaging unnecessary packages and to keep the final EXE size small. If you’re not familiar with virtual environments, use:

```bash
python -m venv myenv
myenv\Scripts\activate   # Windows
pip install pyinstaller
```

#### Basic Usage

Navigate to the directory containing your main Python script and run:

```bash
pyinstaller your_script.py
```

This command:

- Creates a `build/` folder (temporary files used during building)
- Creates a `your_script.spec` file (build configuration)
- Creates a `dist/` folder containing a subfolder named `your_script/` with the executable and all required DLLs/data files.

To create a **single EXE file**, use the `--onefile` flag:

```bash
pyinstaller --onefile your_script.py
```

The single EXE will be placed directly inside `dist/`.

#### Common Options Explained

Here are the most frequently used PyInstaller options:

| Option | Description |
|--------|-------------|
| `--onefile` | Packs everything into a single executable. The user sees only one `.exe` file. |
| `--noconsole` (or `--windowed`) | Hides the console/terminal window when the app runs. Use this for GUI applications (Tkinter, PyQt, etc.). |
| `--icon=icon.ico` | Sets a custom icon for the executable. You must provide an `.ico` file. |
| `--name=MyAppName` | Changes the output executable name (default is the script name). |
| `--add-data "source;dest"` | Includes additional files/folders. On Windows, use `;` as separator; on Linux/macOS use `:`. |
| `--hidden-import=module_name` | Forces inclusion of a module that PyInstaller failed to detect. |
| `--clean` | Cleans PyInstaller cache and removes temporary files before building. |
| `--upx-dir=path` | Uses UPX to compress the executable (reduces size). See section 1.5. |

**Example combining options:**

```bash
pyinstaller --onefile --noconsole --icon=app.ico --name=MyCoolApp my_gui_app.py
```

#### Handling Data Files and Resources

If your application relies on external files (images, JSON configs, SQLite databases, etc.), you must include them in the bundle **and** adjust your code to locate them correctly at runtime.

##### Including Files with `--add-data`

Suppose your project structure is:

```
myapp/
├── main.py
├── config.json
├── images/
│   └── logo.png
└── data/
    └── dataset.csv
```

You would run PyInstaller like this:

```bash
pyinstaller --onefile --add-data "config.json;." --add-data "images;images" --add-data "data;data" main.py
```

- The first part before `;` is the source path relative to your current directory.
- The second part is the destination directory **inside the bundle**. Use `.` to place it in the root of the bundle.

##### Correctly Accessing Bundled Files in Your Code

When PyInstaller runs your app (especially in `--onefile` mode), it extracts files to a temporary folder. The path to this folder is stored in `sys._MEIPASS` (for onefile) or in the executable’s directory (for onedir). To make your code work both during development and when packaged, use this helper function:

```python
import sys
import os

def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller."""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# Usage
config_file = resource_path("config.json")
logo_path = resource_path(os.path.join("images", "logo.png"))
```

Place this function in your main script and use it for every file access that is not a Python import.

#### Advanced Configuration with Spec Files

When you run PyInstaller, it generates a `.spec` file. This file is a Python script that describes exactly how to build your executable. You can edit it manually for advanced control.

**Example `myapp.spec`:**

```python
# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[('config.json', '.'), ('images', 'images'), ('data', 'data')],
    hiddenimports=[],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=None,
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=None)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='MyCoolApp',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,          # same as --noconsole
    icon='app.ico',
)
```

You can modify this file (e.g., add hidden imports, change exe options) and then build using:

```bash
pyinstaller myapp.spec
```

This is especially useful if you need to repeat builds with the same configuration.

#### Troubleshooting PyInstaller

- **“ImportError: No module named …”**  
  Use `--hidden-import=module_name` or add the module to the `hiddenimports` list in the spec file.

- **Missing DLLs or system files**  
  Some libraries (like `tkinter`, `PyQt5`, `numpy`) may require extra attention. Make sure you have the correct versions and use the appropriate hooks (PyInstaller includes many hooks automatically). If issues persist, search online for specific library + PyInstaller solutions.

- **Executable crashes immediately**  
  Run the EXE from a terminal to see error messages. Often the problem is a missing file or an incorrect path. Use `resource_path()` as described.

- **Antivirus flags your EXE**  
  See section 1.6.

### 1.3 Using auto-py-to-exe (Graphical Interface)

If you dislike the command line, `auto-py-to-exe` provides a user‑friendly web interface that internally uses PyInstaller.

#### Installation and Launch

```bash
pip install auto-py-to-exe
auto-py-to-exe
```

A browser window will open at `http://localhost:5000`.

#### Configuring the GUI

- **Script Location**: Browse and select your `.py` file.
- **Onefile**: Choose “One File” to create a single EXE.
- **Console Window**: Select “Window Based (hide the console)” for GUI apps.
- **Icon**: Provide an `.ico` file for a custom icon.
- **Additional Files**: Click “Add Files” or “Add Folder” to include data files. The destination path can be set.
- **Advanced**: You can specify hidden imports, exclude modules, etc.
- **Settings**: Output directory, name, etc.

After configuring, click **“CONVERT .PY TO .EXE”**. The output will appear in the chosen directory (default `output/`).

### 1.4 Alternative Tools: cx_Freeze and Nuitka

While PyInstaller is the most common, you might encounter projects that require other tools.

#### cx_Freeze

- Uses a `setup.py` script.
- Good for complex builds and can generate MSI installers.

**Example `setup.py`:**

```python
from cx_Freeze import setup, Executable

setup(
    name="MyApp",
    version="1.0",
    description="My Application",
    executables=[Executable("main.py", base="Win32GUI" if sys.platform == "win32" else None)]
)
```

Build with:

```bash
python setup.py build
```

#### Nuitka

- Compiles Python to C++ and then to machine code.
- Faster execution and better code protection.
- More complex to use and slower builds.

Basic usage:

```bash
pip install nuitka
nuitka --standalone --onefile --windows-disable-console your_script.py
```

### 1.5 Optimizing and Reducing EXE Size

A single‑file EXE can be large (20–50 MB+). To reduce its size:

1. **Use a virtual environment** with only necessary packages.
2. **Exclude unnecessary modules** with `--exclude-module` (e.g., `--exclude-module tkinter` if not used).
3. **Use UPX** (Ultimate Packer for Executables):
   - Download UPX from https://upx.github.io/.
   - Add the folder containing `upx.exe` to your PATH, or use `--upx-dir=C:\path\to\upx`.
   - PyInstaller will automatically compress the executable when UPX is available.
4. **Avoid `--onefile` if size is critical**; the onedir mode (default) sometimes results in smaller overall size because files are not compressed into a single archive.
5. **Strip debug symbols** in the spec file: set `strip=True` in the EXE object.

### 1.6 Dealing with Antivirus False Positives

Because PyInstaller‑generated executables are often used by malware, some antivirus programs may flag them. To reduce false positives:

- **Code signing**: Obtain a code signing certificate and sign your EXE. This is the most effective but costs money.
- **Use Nuitka** – compiled executables are less likely to be flagged.
- **Avoid UPX** – compressed executables are sometimes more suspicious.
- **Submit false positive reports** to antivirus vendors.
- **Use onedir mode** instead of onefile; sometimes the latter is more likely to be flagged.
- **Keep your Python and PyInstaller versions updated**; newer versions include improvements that reduce detections.

### 1.7 Testing Your EXE

Before distributing:

1. **Run it on your own machine** (with Python installed) – ensure it works.
2. **Run it on a clean machine or a virtual machine** that does **not** have Python installed. This verifies that all dependencies are bundled.
3. **Test different Windows versions** (if possible) to catch compatibility issues.
4. **Check the application logs** if it crashes; you may need to add logging to your script.

---

## Part 2: Running Your App at Windows Startup

Once you have an EXE (or even a `.py` script), you may want it to launch automatically when Windows starts. There are several methods, each with its own use cases.

### 2.1 Overview of Startup Methods

| Method | Best For | Difficulty | Requires Admin? |
|--------|----------|------------|-----------------|
| **Startup Folder** | Personal scripts, simple GUI apps | Very Easy | No |
| **Task Scheduler** | Reliable execution with triggers, high privileges | Medium | Sometimes |
| **Windows Registry** | Hidden execution, system‑level scripts | Medium | Yes (for HKLM) |
| **Windows Service** | Background processes, servers, no user interaction | Hard | Yes |

### 2.2 Method 1: Startup Folder

The Startup folder is the easiest way to make a program run at logon.

#### For a Python Script (`.py`)

1. **Create a batch file** that runs your script:
   - Open Notepad and type:
     ```batch
     @echo off
     python "C:\path\to\your_script.py"
     ```
   - Save it as `run_my_script.bat`.

2. **Create a shortcut** to this batch file:
   - Right‑click the `.bat` file → “Create shortcut”.

3. **Open the Startup folder**:
   - Press `Win + R`, type `shell:startup`, and press Enter.
   - This opens `C:\Users\[YourUsername]\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup`.

4. **Copy the shortcut** into the Startup folder.

Now the script will run every time you log in. The console window will appear unless you modify the batch to hide it (e.g., use `pythonw.exe` for GUI scripts, or add `start /min`).

#### For a Packaged EXE

Simply place a shortcut to your `.exe` in the Startup folder. Right‑click the EXE → “Create shortcut”, then move the shortcut to the Startup folder.

**Alternative**: Create a `.bat` file that starts the EXE silently:

```batch
@echo off
start "" "C:\path\to\your\app.exe"
```

Then place a shortcut to this `.bat` in Startup.

**Pros**: Simple, no admin rights needed.  
**Cons**: Only runs when the user logs in; if the user logs out, the script stops. Not suitable for services that need to run before login.

### 2.3 Method 2: Task Scheduler

Task Scheduler is more powerful and allows you to run tasks at startup, at logon, or at specific times, with optional elevated privileges, even when no user is logged on.

#### Step‑by‑Step Instructions

1. **Open Task Scheduler**:
   - Press `Win + R`, type `taskschd.msc`, press Enter.

2. **Create a new task** (not “Create Basic Task” – the basic wizard lacks advanced options):
   - In the right panel, click **“Create Task…”**.

3. **General Tab**:
   - **Name**: Give your task a descriptive name.
   - **Description**: Optional.
   - **Security options**:
     - Choose **“Run whether user is logged on or not”** if you need the task to run even when no one is logged in (e.g., a server process). You will be prompted to enter your password (stored securely).
     - If you choose **“Run only when user is logged on”**, the task will run at logon (similar to Startup folder but with more control).
   - Check **“Run with highest privileges”** if your script needs administrator rights.

4. **Triggers Tab**:
   - Click **“New…”**.
   - **Begin the task**: Select **“At startup”** (runs when the system boots, before logon) or **“At log on”** (runs after you log in).
   - You can add additional conditions (e.g., delay, repeat).

5. **Actions Tab**:
   - Click **“New…”**.
   - **Action**: **“Start a program”**.
   - **Program/script**: 
     - If you have an EXE, browse and select it.
     - If you have a `.py` script, provide the full path to `python.exe` (e.g., `C:\Python39\python.exe`). You can find the path by running `where python` in a command prompt. For a virtual environment, use the path inside the venv (e.g., `C:\MyApp\venv\Scripts\python.exe`).
   - **Add arguments (optional)**: For a Python script, put the full path to the `.py` file, e.g., `"C:\MyScripts\script.py"`. For an EXE, leave blank unless you need command‑line arguments.
   - **Start in (optional)**: Set this to the folder containing your script or EXE. This ensures relative paths work correctly.

6. **Conditions Tab**:
   - Uncheck **“Stop if the computer switches to battery power”** (if it’s a laptop) and **“Start only if the computer is on AC power”** if you want it to run regardless of power source.

7. **Settings Tab**:
   - Check **“Allow task to be run on demand”**.
   - Check **“Run task as soon as possible after a scheduled start is missed”**.
   - If the task fails, you can set restart options: “If the task fails, restart every:” and choose a time interval.

8. Click **OK**. If you selected “Run whether user is logged on or not”, you’ll be asked to enter your Windows password for security.

**Pros**: Very reliable, can run at boot, can run with elevated privileges, logging options.  
**Cons**: Slightly more complex to set up.

#### Testing the Task

Right‑click the task in Task Scheduler and select **“Run”** to test it immediately. Check the **“Last Run Result”** column for errors (code 0 means success).

### 2.4 Method 3: Windows Registry

The Windows Registry contains keys that tell Windows to launch programs at startup. This method is often used by system administrators and for applications that need to hide from the Startup folder.

**⚠️ Warning**: Editing the registry incorrectly can cause system instability. Always back up the registry before making changes.

#### For the Current User (HKCU)

This runs the program only for the currently logged‑in user.

Using **PowerShell** (run as administrator not required for HKCU):

```powershell
New-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Run" -Name "MyApp" -Value "C:\path\to\app.exe" -PropertyType String
```

For a Python script:

```powershell
New-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Run" -Name "MyScript" -Value "C:\Python39\python.exe C:\path\to\script.py" -PropertyType String
```

#### For All Users (HKLM)

This requires administrator privileges and affects all users on the system.

```powershell
New-ItemProperty -Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Run" -Name "MyApp" -Value "C:\path\to\app.exe" -PropertyType String
```

#### Manual Method (Registry Editor)

1. Press `Win + R`, type `regedit`, press Enter.
2. Navigate to:
   - Current user: `HKEY_CURRENT_USER\SOFTWARE\Microsoft\Windows\CurrentVersion\Run`
   - All users: `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Run`
3. Right‑click in the right pane → **New** → **String Value**.
4. Name it (e.g., `MyApp`).
5. Double‑click the new value and set its data to the command, e.g., `"C:\path\to\app.exe"` or `"C:\Python39\python.exe" "C:\path\to\script.py"`.

**Pros**: Hidden from normal view, can run for all users.  
**Cons**: Less transparent, potential for mistakes, requires registry knowledge.

### 2.5 Method 4: Windows Service (Advanced)

If your application is a long‑running background process (e.g., a web server, a file monitor) and should run even before any user logs in, converting it to a Windows service is the best approach. Python scripts can be turned into services using **NSSM** (Non‑Sucking Service Manager) or **pywin32**.

#### Using NSSM

1. **Download NSSM** from https://nssm.cc/download and extract it (e.g., to `C:\nssm`).
2. **Open Command Prompt as Administrator** and navigate to the NSSM folder.
3. **Install the service**:
   ```batch
   nssm install MyServiceName
   ```
4. A GUI will open. Configure:
   - **Application Path**: Path to `python.exe` (or to your packaged EXE if it’s designed to run as a service).
   - **Startup Directory**: The folder containing your script.
   - **Arguments**: For a Python script, the full path to the `.py` file (e.g., `C:\MyService\service.py`).
   - For an EXE, you can leave arguments blank.
5. Click **Install service**.
6. Open **Services** (`services.msc`), find your service, set its **Startup Type** to “Automatic” (or “Automatic (Delayed Start)”).

**Pros**: Runs independently of user logon, can be started/stopped/restarted, can be monitored.  
**Cons**: More complex, requires the script to be written to handle service events (though NSSM can manage any console app).

#### Using pywin32 (Advanced Python Service)

For a true Python service, you can use `pywin32` to create a service‑aware script. This is outside the scope of this guide, but you can find many tutorials online.

### 2.6 Choosing the Right Method

- **Startup Folder**: For personal scripts or simple GUI apps that should start when you log in.
- **Task Scheduler**: For most reliable startup, especially if you need elevated privileges or want the task to run at boot.
- **Registry**: When you need a hidden startup entry or want to deploy to all users.
- **Windows Service**: For background processes that must run continuously and independently of user sessions.

### 2.7 Important Considerations for Startup Scripts

- **Use Absolute Paths**: Always use full paths in startup commands and within your script. Relative paths depend on the working directory, which may differ when started automatically.

- **Add Logging**: If your script fails silently, you won’t know why. Include logging in your Python code:

  ```python
  import logging
  logging.basicConfig(
      filename='C:/Users/YourUser/startup_log.txt',
      level=logging.ERROR,
      format='%(asctime)s - %(levelname)s - %(message)s'
  )
  try:
      main()
  except Exception as e:
      logging.error("Startup script failed", exc_info=True)
  ```

- **Handle Multiple Instances**: Prevent your script from launching multiple times if triggered multiple times. Use a lock file or check for an existing process.

- **Permissions**: If your script needs to write to protected locations, ensure the startup method runs it with appropriate privileges.

- **Testing**: Always test by restarting or logging off/on. You can also run the task manually from Task Scheduler to check for errors.

- **Console vs. GUI**: If your script uses a console, it will pop up a window at startup. For GUI apps, use `pythonw.exe` (for `.py` scripts) or build with `--noconsole` (for EXE) to hide the console.

---

<a id="combined-workflow-from-script-to-auto-starting-exe"></a>

## Combined Workflow: From Script to Auto‑Starting EXE

Here’s a typical end‑to‑end process:

1. **Develop your Python script** and test it thoroughly.
2. **Create a virtual environment** and install only required packages.
3. **Package the script into an EXE** using PyInstaller (or your preferred tool). Include all data files and set the icon, name, and console options.
4. **Test the EXE** on a clean machine to ensure it works.
5. **Choose a startup method** based on your needs (Startup folder, Task Scheduler, Registry, Service).
6. **Set up the startup**:
   - For Startup folder, create a shortcut and place it in `shell:startup`.
   - For Task Scheduler, create a task with trigger “At startup” or “At log on”.
   - For Registry, add the appropriate key.
   - For Service, use NSSM to install the service.
7. **Add error logging** to your script so you can troubleshoot.
8. **Test the startup** by rebooting or logging out/in.
9. **Monitor and maintain**: Check logs, update the EXE when needed, and re‑apply startup settings if the file location changes.

---

## Additional Tips and Best Practices

- **Version Control**: Keep your source code in a version control system (Git). The EXE is a build artifact and should not be committed.
- **Use a Build Script**: Create a `.bat` or `.ps1` script that runs PyInstaller with all your options, so builds are reproducible.
- **Sign Your Executable**: If you distribute your app publicly, consider code signing to avoid security warnings.
- **Keep Python Updated**: Newer Python versions often produce smaller and faster executables, and PyInstaller is updated to support them.
- **Check Dependencies**: Use `pip freeze > requirements.txt` to document the exact versions used.
- **Handle High DPI**: On Windows, if your GUI appears blurry, add this to your script before creating the window:
  ```python
  import ctypes
  ctypes.windll.shcore.SetProcessDpiAwareness(1)
  ```
- **Minimize Console Flash**: If you use a `.bat` to start your script, you can hide the console by using a VBScript or by calling `pythonw.exe` for GUI scripts.
- **Use a Configuration File**: Store settings in a JSON/YAML file that is located next to the EXE, and use `resource_path()` or `os.path.dirname(sys.executable)` to locate it when frozen.

---

## Conclusion

You now have all the knowledge needed to convert your Python applications into Windows executables and set them to run automatically at startup. Whether you’re building a simple personal tool or a complex background service, the methods described here cover every scenario.

Remember to test thoroughly, handle errors gracefully, and choose the packaging and startup method that best fits your use case. Happy coding!
