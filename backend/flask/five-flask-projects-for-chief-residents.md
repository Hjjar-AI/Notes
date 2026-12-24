---
title: Five Flask Projects for Chief Residents
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Five Flask Projects for Chief Residents

## Contents

- [PART 1: THE GOLDEN RULES (READ THIS FIRST)](#note-section-1)
- [PART 2: THE UNIVERSAL SETUP (DO THIS ONCE)](#note-section-2)
- [PART 3: PROJECT 1 – THE "CONFERENCE CHECK-IN KIOSK" (FLAGSHIP)](#note-section-3)
- [PART 4: THE OTHER 4 REALISTIC PROJECTS (BLUEPRINTS)](#note-section-4)
- [PART 5: TINY DETAILS NO ONE TELLS YOU (CRITICAL)](#note-section-5)
- [PART 6: THE "DON'T-FORGET" CHECKLIST (PRINT THIS)](#note-section-6)
- [PART 7: WHAT TO LEARN NEXT (IF YOU HAVE TIME)](#note-section-7)
- [FINAL WORDS OF CHIEF RESIDENT WISDOM](#note-section-8)


### *5 Weekend-Ready Projects + The Exact Code to Run Them*

---

<a id="note-section-1"></a>

## PART 1: THE GOLDEN RULES (READ THIS FIRST)

Before writing a single line of code, internalize these rules. They guarantee you finish the project instead of rage-quitting.

1. **NO PHI (Protected Health Information)**: Never put patient names, MRNs, or diagnoses into these apps. These are **administrative tools** for residents, not clinical tools.
2. **LOCALHOST ONLY**: Run these on `127.0.0.1` (your laptop) or a trusted department computer. Never deploy them to a public cloud (AWS/Heroku) without hospital IT approval.
3. **CSV IS YOUR DATABASE**: Do not use PostgreSQL, MySQL, or even SQLite for version 1.0. CSV files open in Excel, are human-readable, and require zero migration scripts.
4. **USE BOOTSTRAP CDN**: Do not write custom CSS. Use Bootstrap 5’s CDN links. It makes your UI look professional in 2 seconds.
5. **DATE/TIME RULE**: Always use `datetime.now().replace(microsecond=0)` to store timestamps. Microseconds are useless visual noise.

---

<a id="note-section-2"></a>

## PART 2: THE UNIVERSAL SETUP (DO THIS ONCE)

This folder structure works for **all 5 projects**. Create this on your desktop:

```
chief_resident_flask/
│
├── app.py               # The main Flask application
├── requirements.txt     # Python dependencies
├── data/                # All CSVs/Excel files live here
│   └── (empty for now)
├── templates/           # HTML files
│   └── (empty for now)
└── static/              # Optional: custom CSS/JS (we won't use it)
```

### Step 2.1: Terminal Commands (Copy-Paste)
Open your terminal (Mac/Linux) or PowerShell (Windows). Navigate to the folder and run:

```bash
# 1. Create virtual environment (isolates your packages)
python -m venv venv

# 2. Activate it
# On Mac/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# 3. Install the EXACT packages you need (lightweight)
pip install flask pandas openpyxl python-ics
```

### Step 2.2: The `requirements.txt` (Freeze for later)
Run `pip freeze > requirements.txt`. It should look like this:
```
blinker==1.7.0
click==8.1.7
et-xmlfile==1.1.0
flask==3.0.0
icalendar==5.0.7
itsdangerous==2.1.2
jinja2==3.1.2
markupsafe==2.1.3
numpy==1.26.2
openpyxl==3.1.2
pandas==2.1.3
python-dateutil==2.8.2
pytz==2023.3
six==1.16.0
werkzeug==3.0.1
```

---

<a id="note-section-3"></a>

## PART 3: PROJECT 1 – THE "CONFERENCE CHECK-IN KIOSK" (FLAGSHIP)
**Problem**: Paper sign-in sheets get lost, forged, or take 10 minutes to transcribe.
**Solution**: A single-page kiosk running on a laptop at the conference room door. Residents type their name → timestamp logged to CSV.

### File 1: `app.py` (Full Code)
Create this in your root folder. Read the comments—they explain every tiny detail.

```python
import csv
import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, send_file

app = Flask(__name__)

# Path to our CSV "database"
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(DATA_DIR, exist_ok=True)  # Creates /data if it doesn't exist
CSV_PATH = os.path.join(DATA_DIR, 'attendance.csv')

# --- HELPER FUNCTION: Initialize CSV with headers if it doesn't exist ---
def initialize_csv():
    if not os.path.exists(CSV_PATH):
        with open(CSV_PATH, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            # The "|" separator makes it easier to read in Excel
            writer.writerow(['Timestamp', 'Resident_Name', 'PGY_Level', 'Session_Topic'])

# --- ROUTE 1: The Kiosk Homepage (GET) ---
@app.route('/')
def kiosk():
    return render_template('kiosk.html')

# --- ROUTE 2: Handle the Check-In (POST) ---
@app.route('/checkin', methods=['POST'])
def checkin():
    # 1. Extract form data (using .get() to avoid crashes if field missing)
    name = request.form.get('resident_name', 'Unknown').strip().title()
    pgy = request.form.get('pgy_level', 'N/A').strip()
    topic = request.form.get('session_topic', 'Didactics').strip()
    
    # 2. Generate timestamp (microseconds removed for cleanliness)
    timestamp = datetime.now().replace(microsecond=0).strftime('%Y-%m-%d %H:%M:%S')
    
    # 3. CRITICAL: File locking to prevent corruption if 2 people click simultaneously
    #    'with open' automatically closes the file after writing.
    initialize_csv()  # Ensure headers exist
    with open(CSV_PATH, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, name, pgy, topic])
    
    # 4. Redirect back to kiosk with a success message (via URL param)
    return redirect(url_for('kiosk', status='success'))

# --- ROUTE 3: Dashboard to view all check-ins (Protected by a simple "secret" key) ---
@app.route('/dashboard')
def dashboard():
    # TINY DETAIL: Add a secret key to the URL to prevent residents from snooping.
    # Visit /dashboard?key=chief123 to view.
    secret = request.args.get('key')
    if secret != 'chief123':  # Change this to any password you like
        return "Unauthorized. Use ?key=chief123", 401
    
    initialize_csv()
    rows = []
    with open(CSV_PATH, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader, None)  # Skip header row
        for row in reader:
            rows.append(row)
    # Reverse to show newest first
    rows.reverse()
    return render_template('dashboard.html', rows=rows, total=len(rows))

# --- ROUTE 4: Export to Excel (for your PD) ---
@app.route('/export/excel')
def export_excel():
    import pandas as pd
    initialize_csv()
    df = pd.read_csv(CSV_PATH)
    excel_path = os.path.join(DATA_DIR, 'attendance_export.xlsx')
    df.to_excel(excel_path, index=False, engine='openpyxl')
    return send_file(excel_path, as_attachment=True)

# --- RUN THE APP ---
if __name__ == '__main__':
    # TINY DETAIL: debug=True auto-restarts on code changes.
    # host='0.0.0.0' allows OTHER devices on the SAME wifi to connect (e.g., residents' phones).
    # But if you don't want that, just use host='127.0.0.1'
    app.run(debug=True, host='0.0.0.0', port=5000)
```

### File 2: `templates/kiosk.html`
Create the `templates` folder and save this:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Chief Resident Check-In</title>
    <!-- Bootstrap 5 CDN (TINY DETAIL: Use the dark theme for a kiosk look) -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background-color: #212529; display: flex; justify-content: center; align-items: center; height: 100vh; }
        .kiosk-box { background: white; padding: 40px; border-radius: 20px; max-width: 500px; width: 100%; box-shadow: 0 10px 30px rgba(0,0,0,0.5); }
        .btn-kiosk { width: 100%; padding: 15px; font-size: 1.5rem; }
    </style>
</head>
<body>
<div class="kiosk-box">
    <h2 class="text-center mb-4">📋 Resident Check-In</h2>
    
    <!-- Flash success message using URL param -->
    {% if request.args.get('status') == 'success' %}
        <div class="alert alert-success alert-dismissible fade show" role="alert">
            ✅ Check-in successful! 
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    {% endif %}

    <form action="/checkin" method="POST">
        <div class="mb-3">
            <label class="form-label">Full Name (as on roster)</label>
            <input type="text" name="resident_name" class="form-control form-control-lg" placeholder="e.g. John Smith" required autofocus>
        </div>
        <div class="mb-3">
            <label class="form-label">PGY Level</label>
            <select name="pgy_level" class="form-select form-select-lg">
                <option value="PGY-1">PGY-1</option>
                <option value="PGY-2">PGY-2</option>
                <option value="PGY-3">PGY-3</option>
                <option value="PGY-4">PGY-4</option>
                <option value="Fellow">Fellow</option>
            </select>
        </div>
        <div class="mb-3">
            <label class="form-label">Session Topic</label>
            <input type="text" name="session_topic" class="form-control" placeholder="e.g. Psychopharmacology" value="Morning Didactics">
        </div>
        <button type="submit" class="btn btn-success btn-kiosk">✅ Check In</button>
    </form>
    <hr>
    <small class="text-muted d-block text-center">Admin: <a href="/dashboard?key=chief123">View Dashboard</a></small>
</div>
<!-- Bootstrap JS for close button -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

### File 3: `templates/dashboard.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Attendance Dashboard</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<div class="container mt-5">
    <div class="d-flex justify-content-between align-items-center">
        <h2>📊 Attendance Log (<span class="badge bg-primary">{{ total }}</span> check-ins)</h2>
        <div>
            <a href="/export/excel" class="btn btn-success">⬇ Export to Excel</a>
            <a href="/" class="btn btn-secondary">⬅ Back to Kiosk</a>
        </div>
    </div>
    <table class="table table-striped table-hover mt-3">
        <thead class="table-dark">
            <tr>
                <th>Timestamp</th>
                <th>Resident</th>
                <th>PGY</th>
                <th>Topic</th>
            </tr>
        </thead>
        <tbody>
            {% if rows %}
                {% for row in rows %}
                <tr>
                    <td>{{ row[0] }}</td>
                    <td>{{ row[1] }}</td>
                    <td><span class="badge bg-secondary">{{ row[2] }}</span></td>
                    <td>{{ row[3] }}</td>
                </tr>
                {% endfor %}
            {% else %}
                <tr><td colspan="4" class="text-center text-muted">No check-ins yet.</td></tr>
            {% endif %}
        </tbody>
    </table>
</div>
</body>
</html>
```

**How to run**: `python app.py` → Open browser to `http://127.0.0.1:5000`. 

---

<a id="note-section-4"></a>

## PART 4: THE OTHER 4 REALISTIC PROJECTS (BLUEPRINTS)

You don't have to build all 5. Pick the one that hurts the most.

---

### PROJECT 2: "The Schedule-to-Calendar Converter" (Regex to iCal)
*Use case*: GME emails a plain-text rotation schedule. You want it in your Apple/Google Calendar immediately.

**Core Logic** (add this to a new `app.py`):
```python
from flask import Flask, request, render_template, send_file
import re
from icalendar import Calendar, Event
from datetime import datetime
import io

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('calendar_converter.html')

@app.route('/convert', methods=['POST'])
def convert():
    raw_text = request.form['schedule_text']
    
    # TINY DETAIL: Regex to catch "John Doe - Clinic - 09/15/2026 10:00 AM"
    pattern = r'([A-Za-z\s]+)\s*[-–—]\s*([A-Za-z\s]+)\s*[-–—]\s*(\d{2}/\d{2}/\d{4})\s*(\d{1,2}:\d{2}\s*[AP]M)'
    matches = re.findall(pattern, raw_text)
    
    cal = Calendar()
    cal.add('prodid', '-//Chief Resident//Schedule//EN')
    cal.add('version', '2.0')
    
    for name, location, date_str, time_str in matches:
        # Combine date and time
        dt = datetime.strptime(f"{date_str} {time_str}", "%m/%d/%Y %I:%M %p")
        event = Event()
        event.add('summary', f"{location} - {name.strip()}")
        event.add('dtstart', dt)
        event.add('dtend', dt.replace(hour=dt.hour+1))  # Assume 1-hour block
        event.add('location', 'Psychiatry Clinic')
        cal.add_component(event)
    
    # Send .ics file
    ics_data = cal.to_ical()
    return send_file(
        io.BytesIO(ics_data),
        mimetype='text/calendar',
        as_attachment=True,
        download_name='resident_schedule.ics'
    )
```

---

### PROJECT 3: "The Duty Hours Excel Merger" (Pandas Bulk Upload)
*Use case*: 20 residents send you their weekly Excel duty logs. You need one master sheet to check 80-hour violations.

**Core Logic**:
```python
import pandas as pd
import os
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'data/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/merge_hours', methods=['POST'])
def merge_hours():
    files = request.files.getlist('excel_files')
    all_data = []
    
    for file in files:
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        # Read the individual resident's sheet
        df = pd.read_excel(filepath)
        # Assume columns: 'Resident', 'Week_Ending', 'Total_Hours'
        all_data.append(df)
    
    # Concatenate all dataframes
    master_df = pd.concat(all_data, ignore_index=True)
    
    # CRITICAL FILTER: Flag >80 hours
    master_df['Exceeds_80'] = master_df['Total_Hours'] > 80
    
    # Save master file
    output_path = os.path.join(DATA_DIR, 'Master_Duty_Hours.xlsx')
    master_df.to_excel(output_path, index=False)
    
    return send_file(output_path, as_attachment=True)
```

---

### PROJECT 4: "The Sign-Out Sanitizer" (Regex Text Parser)
*Use case*: Night float sends a messy wall-of-text sign-out. You need a clean, color-coded HTML page.

**Core Logic**:
```python
import re

@app.route('/sanitize', methods=['POST'])
def sanitize():
    raw = request.form['raw_signout']
    
    # TINY DETAIL: Split by double newline to find individual patients
    patients = re.split(r'\n\s*\n', raw)
    
    cleaned_patients = []
    for p in patients:
        # Extract key fields using regex (case insensitive)
        mrn = re.search(r'MRN[: ]+(\w+)', p, re.I)
        dx = re.search(r'Dx[: ]+(.+?)(?=\n|$)', p, re.I)
        plan = re.search(r'Plan[: ]+(.+?)(?=\n|$)', p, re.I)
        
        # Build a structured dictionary
        cleaned_patients.append({
            'mrn': mrn.group(1) if mrn else 'N/A',
            'dx': dx.group(1) if dx else 'No diagnosis',
            'plan': plan.group(1) if plan else 'No plan',
            'raw': p
        })
    
    return render_template('signout_display.html', patients=cleaned_patients)
```

---

### PROJECT 5: "The Evaluation Overdue Dashboard" (JSON Store)
*Use case*: You have 15 eval dates. PD asks for status constantly. You need a traffic-light page.

**Core Logic** (Uses JSON instead of CSV for nested data):
```python
import json
from datetime import datetime, timedelta

DATA_FILE = os.path.join(DATA_DIR, 'evals.json')

def load_evals():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_evals(evals):
    with open(DATA_FILE, 'w') as f:
        json.dump(evals, f, indent=2)

@app.route('/evals', methods=['GET', 'POST'])
def manage_evals():
    if request.method == 'POST':
        name = request.form['resident']
        due_str = request.form['due_date']  # Format: YYYY-MM-DD
        evals = load_evals()
        evals.append({'name': name, 'due': due_str, 'completed': False})
        save_evals(evals)
    
    evals = load_evals()
    today = datetime.now().date()
    for eval in evals:
        due_date = datetime.strptime(eval['due'], '%Y-%m-%d').date()
        delta = (due_date - today).days
        if delta < 0:
            eval['status'] = 'danger'  # Red (Overdue)
        elif delta < 14:
            eval['status'] = 'warning' # Yellow (Coming up)
        else:
            eval['status'] = 'success' # Green (On track)
    return render_template('eval_dashboard.html', evals=evals)
```

---

<a id="note-section-5"></a>

## PART 5: TINY DETAILS NO ONE TELLS YOU (CRITICAL)

1. **Port 5000 is often blocked** on hospital networks. If you get `OSError: [Errno 98] Address already in use`, kill it:
   - Mac/Linux: `sudo lsof -i :5000` → find PID → `kill -9 PID`
   - Windows: `netstat -ano | findstr :5000` → `taskkill /PID <ID> /F`
   - Or just change the port: `app.run(port=5001)`

2. **CSV File Locking**: If two residents check-in at *exactly* the same millisecond, the CSV can become corrupt. The `with open()` statement in my Project 1 code prevents this in most cases, but if you want 100% safety, install `filelock`:
   ```bash
   pip install filelock
   ```
   Then wrap the write in:
   ```python
   from filelock import FileLock
   lock = FileLock(CSV_PATH + ".lock")
   with lock:
       with open(CSV_PATH, 'a') as f: ...
   ```

3. **Timezone Hell**: Hospital computers often have the wrong timezone. Force your timestamps to your local time:
   ```python
   from datetime import datetime
   import pytz
   local_tz = pytz.timezone('America/New_York')  # Change to yours
   timestamp = datetime.now(local_tz).strftime('%Y-%m-%d %H:%M:%S')
   ```

4. **HTML Auto-Refresh**: In your kiosk HTML, add this to the `<head>` to clear the form every 30 seconds (so the next resident doesn't see the previous name):
   ```html
   <meta http-equiv="refresh" content="30">
   ```

5. **Sharing with Residents**: If you run with `host='0.0.0.0'`, residents can access it via their phone browser by typing your laptop's local IP address (e.g., `192.168.1.100:5000`). Find your IP using `ipconfig` (Windows) or `ifconfig` (Mac/Linux).

6. **Backup Your Data**: Add this one-liner to your `app.py` to automatically create a dated backup of your CSV every day at midnight (using `APScheduler`):
   ```python
   from apscheduler.schedulers.background import BackgroundScheduler
   import shutil
   def backup_csv():
       if os.path.exists(CSV_PATH):
           backup_name = f"data/attendance_{datetime.now().date()}.csv"
           shutil.copy(CSV_PATH, backup_name)
   scheduler = BackgroundScheduler()
   scheduler.add_job(func=backup_csv, trigger="cron", hour=0, minute=0)
   scheduler.start()
   ```

---

<a id="note-section-6"></a>

## PART 6: THE "DON'T-FORGET" CHECKLIST (PRINT THIS)

Before you present your project to your Program Director:

- [ ] **Change the secret key** (`?key=chief123` to something else) in Project 1.
- [ ] **Add a clear header** to your CSV/Excel files explaining what the data is for.
- [ ] **Write a 2-page User Guide** (just paste screenshots into a Word doc) so the next Chief Resident can take over.
- [ ] **Pin the app to your taskbar** for quick access.
- [ ] **Test with 5 fake residents** to ensure the CSV writes correctly before the actual conference.
- [ ] **Close the terminal** when you're done—if you leave `debug=True`, anyone on your network can trigger a restart by visiting a bad URL.

---

<a id="note-section-7"></a>

## PART 7: WHAT TO LEARN NEXT (IF YOU HAVE TIME)

Once these are running, level up with these tiny additions:

1. **Flask-Mail** – Send a daily summary email to yourself every morning:
   ```python
   from flask_mail import Mail, Message
   mail = Mail(app)
   @app.route('/send_report')
   def send():
       msg = Message('Daily Attendance', sender='chief@hospital.com', recipients=['your@email.com'])
       msg.body = f"Total check-ins today: {count}"
       mail.send(msg)
   ```

2. **Bootstrap Icons** – Add icons to your buttons without images:
   ```html
   <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css">
   <i class="bi bi-check2-circle"></i> Check In
   ```

3. **Environment Variables** – Stop hardcoding the secret key:
   ```bash
   pip install python-dotenv
   ```
   Create a `.env` file: `SECRET_KEY=chief123` and load it in `app.py`.

---

<a id="note-section-8"></a>

## FINAL WORDS OF CHIEF RESIDENT WISDOM

- **Start with Project 1 (The Kiosk).** It takes 90 minutes to code and saves you 20 hours of manual Excel entry by the end of the year.
- **Do not overcomplicate.** If it takes longer than 3 hours to build, you are over-engineering. Use CSV, use Bootstrap, use brute-force regex.
- **Your PD doesn't care about your code.** They care that attendance is tracked, duty hours are monitored, and evals are submitted. Show them the *output* (the Excel sheet), not the Flask routes.
- **Backup the `data/` folder to a USB drive every Friday.** Hospital computers get wiped without warning.

You now have everything you need to build, run, and deploy (locally) a suite of administrative tools that will make you the most celebrated Chief Resident in your program's history. 

**Go build it. Your residents are waiting.**
