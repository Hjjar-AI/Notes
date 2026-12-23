---
title: Org to Markdown
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Org to Markdown

```python
import os
import re
import zipfile
from io import BytesIO
from flask import Flask, request, render_template_string, send_file

app = Flask(__name__)

# ------------------------------------------------------------
#  Org to Markdown converter
# ------------------------------------------------------------
def sanitize_filename(name: str) -> str:
    """Remove or replace characters unsafe for filenames."""
    unsafe = r'<>:"/\|?*'
    for ch in unsafe:
        name = name.replace(ch, '_')
    # Remove leading/trailing spaces and dots (Windows issue)
    name = name.strip().rstrip('.')
    return name if name else "untitled"

def org_to_md_notes(org_content: str, filename: str) -> list[tuple[str, str]]:
    """
    Split an Org file into (md_filename, md_text) pairs.
    Each top-level heading starts a new note.
    """
    lines = org_content.splitlines()
    notes = []
    current_heading = None
    current_body_lines = []
    
    def save_note():
        if current_heading is not None or current_body_lines:
            title_line = current_heading if current_heading else os.path.splitext(filename)[0]
            body_text = "\n".join(current_body_lines).strip()
            md = f"# {title_line}\n\n{body_text}"
            notes.append((title_line, md))

    heading_re = re.compile(r"^\* (.+)$")

    for line in lines:
        m = heading_re.match(line)
        if m:
            save_note()
            current_heading = m.group(1).strip()
            current_body_lines = []
        else:
            current_body_lines.append(line)

    save_note()

    # Fallback: no headings → whole file becomes one note (filename as title)
    if not notes:
        title = os.path.splitext(filename)[0]
        md = f"# {title}\n\n{org_content.strip()}"
        notes.append((title, md))

    # Now process titles into safe filenames, handling duplicates
    seen = {}
    final_notes = []
    for title, md_text in notes:
        safe = sanitize_filename(title)
        if safe in seen:
            seen[safe] += 1
            safe = f"{safe}_{seen[safe]}"
        else:
            seen[safe] = 0
        final_notes.append((f"{safe}.md", md_text))
    return final_notes

# ------------------------------------------------------------
#  HTML frontend
# ------------------------------------------------------------
HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Org → Markdown Converter</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 2em auto; }
        input, button { font-size: 1em; }
        .note { color: #555; }
        .info { background: #f0f8ff; padding: 0.5em; border-radius: 4px; }
    </style>
</head>
<body>
    <h1>Convert Org notes to Markdown</h1>
    <p class="info">
        Each <code>.org</code> file is split by its top‑level headings (<code>* Title</code>).<br>
        Every heading becomes a separate <code>.md</code> file named after the heading text.<br>
        Files without headings are exported as a single Markdown file named after the input file.
    </p>
    <form method="POST" enctype="multipart/form-data">
        <p>
            <input type="file" name="org_files" multiple accept=".org" required>
        </p>
        <p>
            <button type="submit">Convert &amp; Download ZIP</button>
        </p>
    </form>
    <p class="note">
        Upload one or more <code>.org</code> files. You will receive a ZIP containing all generated <code>.md</code> files.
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
        files = request.files.getlist("org_files")
        if not files or all(f.filename == "" for f in files):
            return "No files selected.", 400

        zip_buffer = BytesIO()
        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
            for file in files:
                if file.filename == "":
                    continue
                try:
                    org_content = file.read().decode("utf-8")
                except UnicodeDecodeError:
                    return f"File '{file.filename}' is not UTF-8 encoded.", 400

                md_notes = org_to_md_notes(org_content, file.filename)
                for md_name, md_text in md_notes:
                    zipf.writestr(md_name, md_text.encode("utf-8"))

        zip_buffer.seek(0)
        return send_file(
            zip_buffer,
            mimetype="application/zip",
            as_attachment=True,
            download_name="markdown_notes.zip"
        )

    return render_template_string(HTML_TEMPLATE)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5007, debug=True)
```
