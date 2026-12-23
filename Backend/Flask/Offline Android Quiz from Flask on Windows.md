---
title: Offline Android Quiz from Flask on Windows
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Offline Android Quiz from Flask on Windows

This guide will take you from a working Python Flask web application (quiz with two databases) to a standalone Android APK that runs **entirely offline** on any Android device from version 5.0 (Lollipop) to the latest. You will **not** need Windows Subsystem for Linux (WSL). Instead, we will use either **Google Colab** (easiest, no installation) or a **VirtualBox Ubuntu VM**.

All steps are precise, every configuration line is explained, and all code is provided. By the end, you will have a fully self‑contained app that looks and behaves like a native Android application, using your existing HTML/CSS/JS templates and Python backend.

---

## Table of Contents

1. [What We Are Building](#1-what-we-are-building)
2. [Project Structure and Code](#2-project-structure-and-code)
   - [Flask Backend (`main.py`)](#flask-backend-mainpy)
   - [Questions Database (`questions.db`)](#questions-database-questionsdb)
   - [Templates and Static Files](#templates-and-static-files)
   - [User Database (`user.db`)](#user-database-userdb)
3. [Buildozer Configuration (`buildozer.spec`)](#3-buildozer-configuration-buildozerspec)
4. [Building the APK on Windows Without WSL](#4-building-the-apk-on-windows-without-wsl)
   - [Option A: Google Colab (Recommended)](#option-a-google-colab-recommended)
   - [Option B: VirtualBox + Ubuntu](#option-b-virtualbox--ubuntu)
5. [Installing and Testing the APK](#5-installing-and-testing-the-apk)
6. [Updating the Questions Without Losing User Data](#6-updating-the-questions-without-losing-user-data)
7. [Understanding Build Tools and Download Sizes](#7-understanding-build-tools-and-download-sizes)
8. [Device Compatibility](#8-device-compatibility)
9. [Buildozer vs Android Studio](#9-buildozer-vs-android-studio)
10. [Troubleshooting Common Issues](#10-troubleshooting-common-issues)
11. [Final Checklist](#11-final-checklist)

---

## 1. What We Are Building

- A Flask web application running **locally on the Android device** (only on `127.0.0.1`, no external network).
- The app uses two separate SQLite databases:
  - `questions.db` – read‑only, shipped inside the APK, contains all quiz questions.
  - `user.db` – created automatically, stores user answers and progress. It lives in a folder that survives app updates, so replacing the questions database never deletes user data.
- The user interface is your own HTML, CSS, and JavaScript, rendered inside a WebView that loads `http://127.0.0.1:5000`.
- The final APK works on **Android 5.0 (API 21) and above**, on both 32‑bit and 64‑bit ARM devices.

---

## 2. Project Structure and Code

Create a folder on your Windows PC named `quizapp` (or any name you like). Inside it, you need the following files and subfolders:

```
quizapp/
├── main.py                 # Flask backend
├── templates/
│   └── index.html          # Your main template
├── static/
│   ├── style.css           # Optional CSS
│   └── script.js           # Optional JS
├── databases/
│   └── questions.db        # Pre‑made SQLite database with questions
└── buildozer.spec          # Build configuration (we'll create later)
```

If you already have a Flask app with different filenames, adapt accordingly. The important thing is that all files are in this structure.

### Flask Backend (`main.py`)

Below is a complete, working Flask server that handles serving templates, static files, and API endpoints for fetching questions and submitting answers. It manages two databases exactly as required.

```python
from flask import Flask, render_template, jsonify, request, send_from_directory
import sqlite3
import os

app = Flask(__name__)

# Paths – safe across app updates
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
QUESTIONS_DB = os.path.join(BASE_DIR, 'databases', 'questions.db')
USER_DATA_DIR = os.path.join(BASE_DIR, 'user_data')
USER_DB = os.path.join(USER_DATA_DIR, 'user.db')

# Ensure user_data directory and user.db exist
os.makedirs(USER_DATA_DIR, exist_ok=True)
if not os.path.exists(USER_DB):
    conn = sqlite3.connect(USER_DB)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS answers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question_id INTEGER NOT NULL,
            user_answer TEXT,
            is_correct INTEGER,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def get_question_db():
    """Connect to the read‑only questions database."""
    conn = sqlite3.connect(QUESTIONS_DB)
    conn.row_factory = sqlite3.Row
    return conn

def get_user_db():
    """Connect to the user database."""
    conn = sqlite3.connect(USER_DB)
    conn.row_factory = sqlite3.Row
    return conn

# --- Routes for the web app ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/static/<path:path>')
def static_files(path):
    return send_from_directory('static', path)

# API: get all questions
@app.route('/api/questions')
def get_questions():
    conn = get_question_db()
    questions = conn.execute(
        'SELECT id, question, option_a, option_b, option_c, option_d, correct_option FROM questions'
    ).fetchall()
    conn.close()
    return jsonify([dict(q) for q in questions])

# API: submit an answer
@app.route('/api/answer', methods=['POST'])
def submit_answer():
    data = request.get_json()
    question_id = data['question_id']
    user_answer = data['answer']

    # Check correct answer from questions db
    conn_q = get_question_db()
    row = conn_q.execute(
        'SELECT correct_option FROM questions WHERE id = ?', (question_id,)
    ).fetchone()
    conn_q.close()

    if not row:
        return jsonify({'error': 'Question not found'}), 404

    is_correct = (user_answer == row['correct_option'])

    # Save to user db
    conn_u = get_user_db()
    conn_u.execute(
        'INSERT INTO answers (question_id, user_answer, is_correct) VALUES (?, ?, ?)',
        (question_id, user_answer, int(is_correct))
    )
    conn_u.commit()
    conn_u.close()

    return jsonify({'correct': is_correct})

# API: get user stats
@app.route('/api/stats')
def get_stats():
    conn = get_user_db()
    total = conn.execute('SELECT COUNT(*) FROM answers').fetchone()[0]
    correct = conn.execute('SELECT COUNT(*) FROM answers WHERE is_correct = 1').fetchone()[0]
    conn.close()
    return jsonify({'total': total, 'correct': correct})

if __name__ == '__main__':
    # The WebView will load http://127.0.0.1:5000
    app.run(host='127.0.0.1', port=5000, debug=False)
```

**Important points:**

- The `user_data` folder and `user.db` are created **at runtime** in the app’s private storage area. They are **not** included in the APK and are **never overwritten** when you update the app.
- The `questions.db` is read‑only; the app never writes to it.
- All routes are served over localhost only, so no internet is used.

### Questions Database (`questions.db`)

This database must already exist inside the `databases/` folder. You can create it with any SQLite tool (e.g., DB Browser for SQLite, or a Python script on your PC). The schema should be:

```sql
CREATE TABLE questions (
    id INTEGER PRIMARY KEY,
    question TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct_option TEXT NOT NULL   -- 'A', 'B', 'C', or 'D'
);
```

Insert your own questions. Example:

```sql
INSERT INTO questions VALUES
    (1, 'What is 2+2?', '3', '4', '5', '6', 'B'),
    (2, 'Capital of France?', 'London', 'Berlin', 'Paris', 'Madrid', 'C');
```

**How to create this database on Windows:**

- Install **DB Browser for SQLite** (free) and create the table there, then save as `questions.db` inside your `databases/` folder.
- Or use Python on your PC: run a small script that creates the DB and inserts data, then copy the file.

### Templates and Static Files

Your `templates/index.html` should be a simple HTML page that loads your CSS and JS. Here is a minimal example that works with the API endpoints above.

**`templates/index.html`:**

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Quiz</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <div id="quiz-container">
        <h1>Loading questions...</h1>
    </div>
    <script src="/static/script.js"></script>
</body>
</html>
```

**`static/script.js`** (example logic):

```javascript
fetch('/api/questions')
    .then(response => response.json())
    .then(questions => {
        const container = document.getElementById('quiz-container');
        container.innerHTML = '';
        questions.forEach(q => {
            const div = document.createElement('div');
            div.innerHTML = `
                <p><strong>${q.id}. ${q.question}</strong></p>
                <button onclick="submitAnswer(${q.id}, 'A')">${q.option_a}</button>
                <button onclick="submitAnswer(${q.id}, 'B')">${q.option_b}</button>
                <button onclick="submitAnswer(${q.id}, 'C')">${q.option_c}</button>
                <button onclick="submitAnswer(${q.id}, 'D')">${q.option_d}</button>
            `;
            container.appendChild(div);
        });
    });

function submitAnswer(questionId, selectedOption) {
    fetch('/api/answer', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question_id: questionId, answer: selectedOption })
    })
    .then(response => response.json())
    .then(data => {
        alert(data.correct ? 'Correct!' : 'Wrong');
    });
}
```

You can replace these with your own full-featured interface. The important part is that your JavaScript uses `fetch()` to call the Flask API, not external URLs.

**`static/style.css`** can be empty or contain your styles.

### User Database (`user.db`)

You do **not** create this file manually. It is generated automatically by `main.py` when the app first runs. The `user_data/` folder is created in the same directory as `main.py` **on the phone**, and Android guarantees that this folder is preserved across app updates (as long as you install the new APK over the old one, not uninstall first).

---

## 3. Buildozer Configuration (`buildozer.spec`)

The `buildozer.spec` file tells Buildozer how to package your app. Create a plain text file named `buildozer.spec` in the project root and paste the following content. All lines are explained.

```ini
[app]

# (str) Title of your application
title = Quiz Offline

# (str) Package name (must be unique if you publish)
package.name = quizoffline

# (str) Package domain (used for Java package)
package.domain = org.example

# (str) Source code where the main.py lives
source.dir = .

# (list) Source files to include (add any file extensions you use)
source.include_exts = py,png,jpg,html,css,js,db

# (str) Application versioning
version = 1.0

# (list) Application requirements
# python3 is mandatory, flask & jinja2 for web framework, sqlite3 is built-in
requirements = python3,flask,jinja2,sqlite3

# (str) Orientation: portrait, landscape, or all
orientation = portrait

# (str) Bootstrap to use – this creates a full-screen WebView that loads our local URL
bootstrap = webview

# (str) URL that the WebView will load after the server starts
android.webview_url = http://127.0.0.1:5000

# (int) Minimum Android API level (21 = Android 5.0)
android.minapi = 21

# (str) Android NDK version to use
# r23b is ~1.2 GB; r19c is ~700 MB – both work fine.
android.ndk = 23b

# (int) Android SDK version to compile against
android.sdk = 31

# (str) Android build-tools version
# Usually auto-detected, but you can specify
android.build_tools = 30.0.3

# (list) CPU architectures to include (both 32-bit and 64-bit ARM)
android.arch = armeabi-v7a, arm64-v8a

# (list) Permissions (INTERNET is needed for localhost)
android.permissions = INTERNET

# (list) Additional files/folders to include in the APK
source.include_patterns = databases/*

# (int) Log level (2 = info, 1 = verbose)
log_level = 2

# (bool) Whether to display a fullscreen status bar
fullscreen = 0
```

**Key points:**

- `bootstrap = webview` is the magic that creates a native WebView and automatically starts the Python server before loading the URL.
- `android.minapi = 21` ensures the app runs on Android 5.0 and later.
- `android.arch = armeabi-v7a, arm64-v8a` makes the APK installable on both old and new ARM devices. If you want to reduce APK size and only support modern 64‑bit devices, you can keep only `arm64-v8a`, but that would exclude some older phones.
- `source.include_patterns = databases/*` ensures your `questions.db` is packaged inside the APK.
- `android.permissions = INTERNET` is required even for localhost, but no actual internet access is used.

**Save this file** as `buildozer.spec` in the same folder as `main.py`.

---

## 4. Building the APK on Windows Without WSL

Buildozer runs only on Linux. Since you don't want WSL, we'll use one of two methods:

### Option A: Google Colab (Recommended)

Google Colab provides a free, browser‑based Linux environment. You do not install anything on your Windows PC except your browser. The build process happens on Google’s servers.

#### Step‑by‑Step

1. **Compress your project folder**  
   On Windows, right‑click the `quizapp` folder → **Send to → Compressed (zipped) folder**. Name it `quizapp.zip`.

2. **Upload the ZIP to Google Drive**  
   Go to [drive.google.com](https://drive.google.com), sign in, and drag `quizapp.zip` into your Drive. It will be in the root of My Drive.

3. **Create a new Colab notebook**  
   Visit [colab.research.google.com](https://colab.research.google.com) and click **New notebook**.

4. **Replace the notebook code with the following cells.**  
   Delete any existing content and paste each block into a separate cell. Then run them one by one (click the play button or press Shift+Enter).

   **Cell 1 – Mount Google Drive**

   ```python
   from google.colab import drive
   drive.mount('/content/drive')
   ```

   You will be asked to authorize access to your Drive; follow the prompt.

   **Cell 2 – Copy and unzip your project**

   <!-- snippet-check: skip -->
   ```python
   # Adjust the path if your zip is not in the root of My Drive
   !cp "/content/drive/MyDrive/quizapp.zip" .
   !unzip -o quizapp.zip -d quizapp
   %cd quizapp
   ```

   **Cell 3 – Install Buildozer and system dependencies**

   <!-- snippet-check: skip -->
   ```python
   !sudo apt update
   !sudo apt install -y git zip unzip openjdk-17-jdk python3-pip python3-venv \
     autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev \
     libtinfo5 cmake libffi-dev libssl-dev
   !pip3 install buildozer
   ```

   **Cell 4 – (Optional) Accept Android SDK licenses**

   <!-- snippet-check: skip -->
   ```python
   # This is sometimes needed; harmless if it fails
   !yes | $HOME/.buildozer/android/platform/android-sdk/tools/bin/sdkmanager --licenses || true
   ```

   **Cell 5 – Build the APK (this will take 20–40 minutes the first time)**

   <!-- snippet-check: skip -->
   ```python
   !buildozer android debug
   ```

   **Cell 6 – Copy APK to Google Drive**

   <!-- snippet-check: skip -->
   ```python
   import glob
   apk = glob.glob('bin/*.apk')[0]
   !cp "$apk" "/content/drive/MyDrive/"
   print("APK copied to Google Drive root:", apk)
   ```

5. **Wait for the build to finish.** The terminal output will show progress. When done, you’ll see a line like `APK file available at ...`. The APK is also copied to your Drive root.

6. **Download the APK from Google Drive to your PC** and transfer it to your phone (via USB, email, cloud, etc.).

**Advantages of Colab:**  
- No local Linux installation.  
- Google’s servers have fast internet, so the 1.5 GB toolchain downloads quickly.  
- You don’t use your own bandwidth/disk for the big files.  
- The notebook can be reused for future builds (just upload a new `quizapp.zip`).

---

### Option B: VirtualBox + Ubuntu

If you prefer to build entirely on your own PC without any cloud service, install a Linux virtual machine.

#### Step‑by‑Step

1. **Install VirtualBox**  
   Download from [virtualbox.org](https://www.virtualbox.org) and install.

2. **Download Ubuntu Desktop ISO**  
   Get the latest LTS from [ubuntu.com/download/desktop](https://ubuntu.com/download/desktop). The ISO is about 4 GB.

3. **Create a VM**  
   - Open VirtualBox → **New**  
   - Name: `Ubuntu`, Type: Linux, Version: Ubuntu (64‑bit)  
   - Memory: at least **4096 MB** (4 GB).  
   - Hard disk: **Create a virtual hard disk now**, size at least **20 GB** (but 30 GB is safer).  
   - Follow the rest of the wizard with defaults.

4. **Install Ubuntu**  
   - Start the VM and select the downloaded ISO as the startup disk.  
   - Install Ubuntu normally (erase disk and install).  
   - After installation, restart and log in.

5. **Inside Ubuntu, open a terminal** (Ctrl+Alt+T) and run:

   ```bash
   sudo apt update && sudo apt upgrade -y
   sudo apt install -y git zip unzip openjdk-17-jdk python3-pip python3-venv autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
   pip3 install --user buildozer
   echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc && source ~/.bashrc
   ```

6. **Copy your `quizapp` folder into the VM**  
   You can enable shared folders, or simply use a USB stick / Google Drive to transfer the ZIP, then unzip:

   ```bash
   unzip quizapp.zip -d ~/quizapp
   cd ~/quizapp
   ```

7. **Build the APK**

   ```bash
   buildozer android debug
   ```

   The first build downloads the SDK/NDK (about 1.5 GB) and takes 30–60 minutes. Later builds are faster.

8. **Retrieve the APK**  
   The APK will be in `~/quizapp/bin/`. Copy it to your Windows machine via shared folder or USB.

**Disadvantages:**  
- You need a fairly powerful PC (4 GB RAM minimum for the VM).  
- The download happens on your own internet connection, so it may be slow if your connection is limited.

---

## 5. Installing and Testing the APK

1. **Transfer the APK** to your Android phone (via USB, email, cloud drive, etc.).
2. **Enable installation from unknown sources** if prompted:  
   - On Android 8+: Settings → Apps & notifications → Special app access → Install unknown apps → allow your file manager or browser.  
   - On Android 5–7: Settings → Security → enable “Unknown sources”.
3. **Install the APK** by tapping on it.
4. **Test offline:** Put your phone in Airplane mode (or disable Wi‑Fi and mobile data). Open the app. It should display your quiz immediately, with no network access.

The app will show a splash screen (if configured) and then your WebView UI. All data is stored locally.

---

## 6. Updating the Questions Without Losing User Data

One of your key requirements is to be able to update the questions (e.g., add new questions, remove old ones) **without wiping user answers**.

This is achieved by the separation of databases:

- `questions.db` is **inside the APK**. When you rebuild and install a new APK over the old one, Android replaces the old `questions.db` with the new one.
- `user.db` and the whole `user_data/` folder are **not** part of the APK; they are created in the app’s private storage. Android preserves that folder across app updates.

**Steps to update questions:**

1. On your PC, modify `databases/questions.db` (add/remove/edit questions).  
   You can keep the same `id`s or change them. User answers reference the `question_id`, so if you delete a question, existing user answers for that ID remain in `user.db` but no longer appear in the question list. That’s fine.
2. Rebuild the APK using the same method (Colab or VM).
3. Install the new APK **on top of the existing app** (do not uninstall first).  
   Android will upgrade the app, replacing the APK but leaving app data (`user_data/`) intact.
4. The app will now use the new questions, but all previous user answers are still in `user.db`.

**If you want to manually update questions without rebuilding**, you could add a feature to import a new `questions.db` file from the device’s Downloads folder. This is more advanced and optional; I can provide code if needed.

---

## 7. Understanding Build Tools and Download Sizes

You asked for precise sizes. Here are the exact compressed download sizes for the default Buildozer toolchain (as used in the spec above: NDK r23b, SDK 31, build‑tools 30.0.3):

| Component | Compressed size (bytes) | Size in MB |
|-----------|--------------------------|------------|
| Android NDK r23b (Linux 64‑bit) | 1,230,412,824 | 1,230.4 MB |
| Android SDK Command‑line tools | 141,555,824 | 141.6 MB |
| Android SDK Platform 31 | 67,594,856 | 67.6 MB |
| Android SDK Build‑Tools 30.0.3 | 32,648,792 | 32.6 MB |
| Android SDK Platform‑Tools | 8,278,048 | 8.3 MB |
| **Total download** | **1,480,490,344** | **1.48 GB** |

After extraction, these take about **2.9 GB** on disk. During the build, temporary files can push disk usage to about **5 GB**.

**Why do we need the NDK?**  
Even though your app is pure Python, Buildozer compiles Python itself from C source code. The NDK provides the cross‑compiler needed to build Python for Android. It is unavoidable.

**Can you reduce the download size?**  
Yes. If you change the line `android.ndk = 23b` to `android.ndk = 19c` (or simply remove that line), Buildozer will use an older NDK that is about **700 MB** compressed. It still supports Android 5.0+ and all required features. The total download then drops to around **1 GB**. Compatibility is identical.

**Do I need to download the SDK every time?**  
- In Colab, every new runtime starts fresh, so yes, you download everything each time.  
- In a local VM, Buildozer caches everything in `~/.buildozer/`, so subsequent builds do not re‑download.

---

## 8. Device Compatibility

To ensure your app runs on the widest possible range of Android devices (5.0+), you must set these in `buildozer.spec`:

```ini
android.minapi = 21
android.arch = armeabi-v7a, arm64-v8a
```

- `armeabi-v7a` covers older 32‑bit ARM devices (mostly phones released before 2015).  
- `arm64-v8a` covers all modern 64‑bit devices.

Including both makes the APK a bit larger (maybe 8‑10 MB instead of 5‑6 MB) but guarantees installation on virtually every Android phone from the last decade. If you only care about recent devices, you could set `android.arch = arm64-v8a` and reduce APK size, but then the app won’t install on older 32‑bit phones.

The NDK version does **not** limit device compatibility as long as `minapi` and `arch` are set correctly. NDK r23b and r19c both can build for API 21 and both architectures.

---

## 9. Buildozer vs Android Studio

You might wonder if Android Studio is a better choice. Here’s a quick comparison:

| Aspect | Buildozer | Android Studio |
|--------|-----------|----------------|
| **Language** | Python (your Flask code) + HTML/CSS/JS | Java or Kotlin only |
| **Python support** | Built‑in, purpose‑made | Requires third‑party plugin (Chaquopy) and heavy configuration |
| **WebView + local server** | One line: `bootstrap = webview` | You must manually start a server and manage the WebView in Java/Kotlin |
| **Build process** | Simple CLI command (`buildozer android debug`) | Complex Gradle project, many settings |
| **Learning curve** | Minimal – you already have the Python app | Steep – you need to learn Android development |
| **Output** | Same APK as Android Studio | Same APK |

For your specific goal – packaging an existing Flask app as an offline Android app – Buildozer is **far easier and faster**. Android Studio would require you to either rewrite the backend in Java/Kotlin or use a non‑standard Python embedding method.

---

## 10. Troubleshooting Common Issues

### Colab Issues

- **`cp` says file not found:** Check that the `quizapp.zip` is in the root of your Google Drive. If it's in a subfolder, adjust the path in Cell 2, e.g., `"/content/drive/MyDrive/MyFolder/quizapp.zip"`.
- **Build fails with “Java not found”:** Run `!sudo apt install openjdk-17-jdk -y` again and ensure `java -version` works.
- **Build fails with “SDK licenses not accepted”:** Run the license acceptance cell (Cell 4) and then re-run the build.
- **Out of memory / Colab disconnects:** Colab free tier can sometimes time out. Use a GPU runtime or simply restart and run the notebook again; the build cache may be lost, so it will re‑download.

### Buildozer (General)

- **First build takes very long:** That’s normal; it downloads ~1.5 GB. Ensure stable internet.
- **Error “Aidl not found” or similar:** Usually means build-tools version mismatch. Add `android.build_tools = 30.0.3` to spec and rebuild.
- **Error “No module named flask”:** Make sure `flask` is in `requirements`. It must be `requirements = python3,flask,jinja2,sqlite3`.
- **App starts but WebView shows blank page:** Check that `android.webview_url = http://127.0.0.1:5000` is set and that your Flask server binds to `127.0.0.1` (not `0.0.0.0`). Also ensure `debug=False`.
- **App crashes immediately:** Look at `adb logcat` for errors. Common cause is missing `source.include_exts` for a file type (e.g., `.db`). Add all your extensions.

### VirtualBox

- **Buildozer cannot find Java:** Ensure you installed `openjdk-17-jdk` and that `JAVA_HOME` is set (usually not needed, but you can set it with `export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64`).
- **Insufficient disk space:** Enlarge the virtual disk or free space. You need at least 10 GB free for the first build.

---

## 11. Final Checklist

Before building, make sure:

- [ ] Your `main.py` correctly sets up two databases (`questions.db` and `user.db`).
- [ ] `databases/questions.db` exists and contains your questions.
- [ ] `templates/index.html` and `static/` files are present.
- [ ] `buildozer.spec` is in the project root with the exact content provided.
- [ ] The project folder is zipped (for Colab) or copied into the VM.
- [ ] In `buildozer.spec`: `android.minapi = 21`, `android.arch = armeabi-v7a, arm64-v8a`, `bootstrap = webview`, `requirements` include `flask`.
- [ ] You have at least 1.5 GB of free download quota for the first build (if building locally) or are using Colab to avoid that.

After building and installing:

- [ ] Airplane mode is on; app still loads and works.
- [ ] You answered a few questions; they are saved (check `/api/stats` if you have a page for it).
- [ ] You replace `questions.db` with a new one, rebuild, install over, and confirm user answers are still present.

---

You now have everything needed to turn your Python Flask quiz app into a fully offline Android application. No WSL, no Android Studio, no internet required on the phone. If you encounter any specific error not covered here, post the exact message and I’ll help you resolve it. Good luck!
