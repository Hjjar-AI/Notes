---
title: NotallyX to Markdown
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# NotallyX to Markdown

```python
import sqlite3
import json
import os
import re
import zipfile
import tempfile
from io import BytesIO
from flask import Flask, request, render_template_string, send_file

app = Flask(__name__)

# ------------------------------------------------------------
#  File name utilities
# ------------------------------------------------------------
def sanitize_filename(name: str) -> str:
    for ch in r'<>:"/\|?*':
        name = name.replace(ch, '_')
    name = name.strip().rstrip('.')
    return name if name else "untitled"

# ------------------------------------------------------------
#  NotallyX → Markdown converter (improved)
# ------------------------------------------------------------
def convert_database(db_bytes: bytes) -> list[tuple[str, str]]:
    with tempfile.NamedTemporaryFile(delete=False, suffix='.db') as tmp:
        tmp.write(db_bytes)
        db_path = tmp.name

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='BaseNote'")
    if not cursor.fetchone():
        conn.close()
        os.unlink(db_path)
        raise ValueError("Table 'BaseNote' not found. Not a valid NotallyX database?")

    cursor.execute("""
        SELECT id, title, type, body, items, labels
        FROM BaseNote
        ORDER BY id
    """)
    rows = cursor.fetchall()
    conn.close()
    os.unlink(db_path)

    if not rows:
        raise ValueError("No notes found in the database.")

    markdown_files = []
    name_counter = {}

    for row in rows:
        note_id = row['id']
        title = row['title'].strip() if row['title'] else f"Untitled_{note_id}"
        body = row['body'] if row['body'] else ""
        items_raw = row['items'] if row['items'] else ""
        labels = row['labels'].strip() if row['labels'] else ""

        # Start building Markdown
        md_lines = [f"# {title}", ""]
        if labels:
            md_lines.append(f"**Labels:** {labels}")
            md_lines.append("")

        # --- Detect checklist items (priority over type) ---
        checklist_items = []

        # Try to parse 'items' column even if the type is not '1'
        if items_raw and items_raw.strip():
            try:
                parsed = json.loads(items_raw)
                if isinstance(parsed, list):
                    for item in parsed:
                        if isinstance(item, dict):
                            text = item.get('body', '') or item.get('title', '') or ''
                            checked = item.get('checked', False)
                            if text:
                                checklist_items.append((checked, text))
                        elif isinstance(item, str):
                            checklist_items.append((False, item))
            except (json.JSONDecodeError, TypeError):
                pass   # items_raw is not valid JSON → fallthrough to body

        if checklist_items:
            # Include the body as description (if any)
            if body.strip():
                md_lines.append(body.strip())
                md_lines.append("")
            # Append checklist
            for checked, text in checklist_items:
                checkbox = "[x]" if checked else "[ ]"
                md_lines.append(f"- {checkbox} {text}")
        else:
            # No valid checklist → use body
            md_lines.append(body)

        markdown_text = "\n".join(md_lines)

        # Generate filename
        safe_name = sanitize_filename(title)
        if safe_name in name_counter:
            name_counter[safe_name] += 1
            safe_name = f"{safe_name}_{name_counter[safe_name]}"
        else:
            name_counter[safe_name] = 0
        filename = f"{safe_name}.md"

        markdown_files.append((filename, markdown_text))

    return markdown_files

# ------------------------------------------------------------
#  HTML Frontend (unchanged)
# ------------------------------------------------------------
HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>NotallyX → Joplin Converter</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 2em auto; }
        input, button { font-size: 1em; }
        .info { background: #f0f8ff; padding: 1em; border-radius: 4px; margin-bottom: 1em; }
        .note { color: #555; }
    </style>
</head>
<body>
    <h1>NotallyX → Joplin Markdown</h1>
    <div class="info">
        <strong>How to use:</strong><br>
        1. Export your NotallyX database (usually a <code>.db</code> file).<br>
        2. Upload it here.<br>
        3. Download the ZIP containing all your notes as <code>.md</code> files.<br>
        4. In Joplin, go to <strong>File → Import → MD (Markdown)</strong> and select the unzipped folder.
    </div>
    <form method="POST" enctype="multipart/form-data">
        <p>
            <input type="file" name="db_file" accept=".db,.sqlite,.sqlite3" required>
        </p>
        <p>
            <button type="submit">Convert &amp; Download ZIP</button>
        </p>
    </form>
    <p class="note">
        Checklists are automatically detected from the <code>items</code> column (even if <code>type</code> is not exactly '1').
    </p>
</body>
</html>
"""

# ------------------------------------------------------------
#  Routes
# ------------------------------------------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files.get("db_file")
        if not file or file.filename == "":
            return "No file selected.", 400

        try:
            db_bytes = file.read()
            md_files = convert_database(db_bytes)
        except Exception as e:
            return f"<h2>Error</h2><p>{str(e)}</p><a href='/'>← Back</a>", 400

        zip_buffer = BytesIO()
        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
            for filename, md_content in md_files:
                zipf.writestr(filename, md_content.encode("utf-8"))

        zip_buffer.seek(0)
        return send_file(
            zip_buffer,
            mimetype="application/zip",
            as_attachment=True,
            download_name="notallyx_to_joplin.zip"
        )

    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5588, debug=True)
```
