---
title: Desktop Launchers
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Desktop Launchers

## Contents

- [Part 1: The Beginner’s Basics 🐣](#note-section-1)
- [Part 2: The Intermediate Craft 🛠️](#note-section-2)
- [Part 3: The Advanced Mastery 🧠](#note-section-3)
- [🚨 Full Advanced Example](#note-section-4)
- [🧪 Validation & Debugging](#note-section-5)
- [📋 Quick Troubleshooting Guide](#note-section-6)
- [📚 Final Pro Tips](#note-section-7)


Here is your **complete, all-in-one guide to Ubuntu Desktop Launchers**, taking you from absolute beginner to power user. 

We will explore `.desktop` files—the heart of application shortcuts in Linux—and how to master them.

---


<a id="note-section-1"></a>

## Part 1: The Beginner’s Basics 🐣

### What is a Desktop Launcher?
A **desktop launcher** is simply a text file ending in `.desktop`. It tells your Ubuntu system:
- The **name** of the application.
- The **command** to run it.
- The **icon** to display.
- Where it belongs in the application menu.

Think of it as the Linux equivalent of a Windows `.lnk` shortcut or a macOS `.app` bundle—but entirely human-readable.

### Where do they live?
| Location | Purpose |
|---|---|
| `~/Desktop` | Icons that appear directly on your screen. |
| `~/.local/share/applications/` | Your personal application menu (visible only to you). **This is your go-to folder for custom launchers.** |
| `/usr/share/applications/` | System-wide menu (visible to all users). Managed by the system—do not edit these manually unless you know what you are doing. |
| `~/.config/autostart/` | Programs that launch automatically when you log in. |

### The Easiest Way to Create a Launcher (Copy & Paste)
If an app is already installed, its launcher lives in `/usr/share/applications/`. 

1. Open your file manager, press `Ctrl+L`, type `/usr/share/applications/`, and hit Enter.
2. Find the app you want (e.g., `firefox.desktop`).
3. **Right-click** it and select **Copy**.
4. Go to your `Desktop` folder, right-click an empty space, and select **Paste**.
5. **Crucial Step**: Right-click the new icon on your desktop and select **"Allow Launching"**. (Ubuntu does this for security).
6. Double-click it to launch!

---

<a id="note-section-2"></a>

## Part 2: The Intermediate Craft 🛠️

When your app isn't in the system menu (e.g., downloaded AppImages, custom scripts, or portable apps), you must build the launcher manually.

### Step 1: Make your file executable
Before you make a launcher, ensure your actual program can run. Right-click your program file → Properties → Permissions → tick **"Allow executing file as program"**. 
Or use the terminal:
```bash
chmod +x /path/to/your-program
```

### Step 2: Create the .desktop file
Right-click on your desktop → "New Document" → "Empty Document" and rename it to `MyApp.desktop`. 

### Step 3: Write the basic structure
Open the file with a text editor and paste this template:

```ini
[Desktop Entry]
Type=Application
Name=My Awesome App
Comment=A short description of what this does
Exec=/path/to/your-program
Icon=/path/to/an-icon.png
Terminal=false
Categories=Utility;
```

**The Crucial Fields (Intermediate Level):**

- **`Exec`**: The full, absolute path to your program. **Important**: `~` (tilde) and `$HOME` do **not** work here! You must use the full path (e.g., `/home/bob/Downloads/app.AppImage`).
- **`Icon`**: You can use an absolute path (`/home/bob/Pictures/icon.png`) OR a system icon name (`firefox`, `gnome-calculator`).
- **`Terminal`**: 
  - `false` = runs silently in the background (good for GUI apps).
  - `true` = opens a terminal window to run the command (essential for scripts that require user input or show logs).

### Step 4: Make the launcher executable
Just like the program, the `.desktop` file itself needs execute permissions:
```bash
chmod +x ~/Desktop/MyApp.desktop
```
Now your launcher is ready!

---

<a id="note-section-3"></a>

## Part 3: The Advanced Mastery 🧠

Here is where we dig into the true power of the XDG Desktop Specification. 

### 1. The `Exec` Field: Dynamic Arguments
If your app opens files or URLs, you must use **% codes** so the system passes the clicked file to the app correctly.

| Code | Meaning | When to use |
|---|---|---|
| `%f` | Single file path | For a text editor opening one document |
| `%F` | Multiple file paths | For opening many files at once |
| `%u` | Single URL | For a web browser |
| `%U` | Multiple URLs | For an email client opening multiple links |
| `%i` | Icon field | Passes the icon to the app |
| `%c` | Name field | Passes the app name |

**Example** (A file manager launcher):
```ini
Exec=nautilus %F
```
*If you double-click a folder, `%F` is replaced with that folder's path.*

---

### 2. Environment Variables & Shell Parsing
The `Exec` field **does not** use a Bash shell by default. You cannot use `|` (pipes), `>` (redirects), or `$(...)`. 

**To use shell features**, wrap your command in `sh -c`:
```ini
Exec=sh -c "myapp --config $HOME/.config/myapp/settings.ini > /tmp/myapp.log 2>&1"
```

**To set custom environment variables**, use the `env` command (essential for forcing GPU usage or specific Java versions):
```ini
Exec=env __GL_SHADER_DISK_CACHE_SKIP_CLEANUP=1 QT_QPA_PLATFORM=wayland myapp
```

---

### 3. The Dock & StartupWMClass (Fixing duplicate icons)
Does your app open, but the dock shows a generic grey gear instead of your launcher icon? Or does it create a *separate* dock icon?

You need to tell the system how to match the running window to your launcher. This is done with **`StartupWMClass`**.

1. Launch your app.
2. Open a terminal and run:
   ```bash
   xprop WM_CLASS
   ```
3. Click on your running application window. The terminal will print something like:
   ```
   WM_CLASS(STRING) = "google-chrome", "Google-chrome"
   ```
4. Use the **second** string (the "instance" name) in your launcher:
   ```ini
   StartupWMClass=Google-chrome
   StartupNotify=true
   ```
Now the dock will correctly group the window with your launcher.

---

### 4. Right-Click Actions (Quicklists)
Add custom entries to an app's right-click menu in the dock.

**Example**: A music player with playback controls.

```ini
[Desktop Entry]
Type=Application
Name=My Music Player
Exec=/usr/bin/music-app
Actions=PlayPause;Next;Previous;

[Desktop Action PlayPause]
Name=Play / Pause
Exec=music-app --toggle

[Desktop Action Next]
Name=Next Track
Exec=music-app --next

[Desktop Action Previous]
Name=Previous Track
Exec=music-app --prev
```

---

### 5. File Associations (MIME Types)
If you want your app to handle specific file extensions (e.g., `.png`, `.mp3`), add the `MimeType` field:

```ini
MimeType=image/png;image/jpeg;image/gif;video/mp4;
```

After adding this, you must tell the system to update the database:
```bash
update-desktop-database ~/.local/share/applications/
```
Now, when you right-click a PNG file, your app will appear in the "Open With" list.

---

### 6. Conditional Visibility
Control exactly *where* your launcher appears:

- **`OnlyShowIn=GNOME;Unity;`** – Only shows in GNOME or Unity desktop environments.
- **`NotShowIn=KDE;XFCE;`** – Hides it in KDE or XFCE.
- **`NoDisplay=true`** – Hides it from the application menu entirely (useful for background helpers).
- **`TryExec=myapp`** – If `myapp` is not installed, the launcher will hide itself from the menu.

---

### 7. Autostart (Run on Login)
To automatically start your app when you log into Ubuntu:
1. Copy your `.desktop` file to `~/.config/autostart/`
2. In GNOME, you can manage these via the "Startup Applications" utility.
3. For deeper control, add `X-GNOME-Autostart-Phase=Initialization` to run it before the desktop fully loads.

---

### 8. Internationalization (Multiple Languages)
Make your launcher speak the user's language:
```ini
Name=Firefox
Name[fr]=Firefox
Name[de]=Firefox
Comment=Web Browser
Comment[es]=Navegador web
```

---

<a id="note-section-4"></a>

## 🚨 Full Advanced Example

Here is a complete, production-ready launcher for a hypothetical AppImage application:

```ini
[Desktop Entry]
Version=1.0
Type=Application
Name=My Design Studio
Comment=Professional vector graphic design
Exec=env GDK_BACKEND=wayland /home/bob/Apps/designer.AppImage --no-sandbox %F
Icon=/home/bob/Apps/designer-icon.png
Terminal=false
StartupNotify=true
StartupWMClass=designer-studio
Categories=Graphics;2DGraphics;VectorGraphics;
MimeType=image/svg+xml;application/x-design;
Keywords=vector;draw;illustrator;
Actions=NewFile;Recover;

[Desktop Action NewFile]
Name=Start New Project
Exec=/home/bob/Apps/designer.AppImage --new

[Desktop Action Recover]
Name=Recover Autosave
Exec=/home/bob/Apps/designer.AppImage --recover-last
```

---

<a id="note-section-5"></a>

## 🧪 Validation & Debugging

If your launcher isn't working, use the official validator tool. Install it, then test your file:

```bash
sudo apt install desktop-file-utils
desktop-file-validate ~/Desktop/MyApp.desktop
```

This will tell you exactly which line has a syntax error.

---

<a id="note-section-6"></a>

## 📋 Quick Troubleshooting Guide

| Symptom | Diagnosis | Fix |
|---|---|---|
| Double-click opens in Text Editor | Missing execute permission | `chmod +x` or "Allow Launching" |
| Icon is a grey gear (⚙️) | Icon path is invalid or missing | Use an absolute path (e.g., `/home/bob/icon.png`) |
| App launches, but dock icon is duplicated/grey | Missing `StartupWMClass` | Use `xprop` to find the class and add it |
| App runs in terminal but not from launcher | Using `~` or relative paths | Replace with absolute paths (e.g., `/home/bob/`) |
| Menu doesn't show your new launcher | Database not updated | Run `update-desktop-database ~/.local/share/applications/` |
| `%F` or `%U` arguments aren't working | Wrong code for the job | Use `%f` for single files, `%F` for multiple |

---

<a id="note-section-7"></a>

## 📚 Final Pro Tips

1. **Global Overrides**: If you want to override a system launcher (e.g., change `firefox.desktop`), never edit the one in `/usr/share/`. Instead, copy it to `~/.local/share/applications/` and edit it there. Your user folder takes priority.
2. **Hidden Directories**: The `.local` folder is hidden. In your file manager, press `Ctrl+H` to see it.
3. **Backup**: Keep all your custom `.desktop` files in a cloud drive. If you reinstall Ubuntu, just copy them back to `~/.local/share/applications/` and all your shortcuts are instantly restored!

You are now fully equipped to create, customize, and debug any desktop launcher on Ubuntu. Happy customizing! 🎉
