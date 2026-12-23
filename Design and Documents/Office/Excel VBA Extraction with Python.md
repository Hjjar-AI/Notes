---
title: Excel VBA Extraction with Python
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Excel VBA Extraction with Python

For corrected OOXML/OLE container distinctions, workbook generation and password-error diagnosis, see [generation and compatibility](Excel%20VBA%20Generation%20and%20Compatibility.md).

## Contents

- [1. The Fundamental Truth About VBA Storage](#note-section-1)
- [2. Tool 1: `oletools` (The Swiss Army Knife)](#note-section-2)
- [3. Tool 2: `pyOpenVBA` (The Programmatic Manipulator)](#note-section-3)
- [4. Tool 3: `XlsxWriter` + `vba_extract.py` (The Binary Carrier)](#note-section-4)
- [5. Tool 4: `msoffcrypto` (The Gatekeeper for Workbook Passwords)](#note-section-5)
- [6. Comparison Matrix (At a Glance)](#note-section-6)
- [7. Common Recipes / Use Cases](#note-section-7)
- [8. Troubleshooting Reference (Errors You Faced)](#note-section-8)
- [9. Pro Tips for Your Specific File (`my.xlsm`)](#note-section-9)
- [10. Conclusion](#note-section-10)


This guide is the culmination of all the troubleshooting, debugging, and research we’ve done. Here, you'll find a complete reference for every tool discussed, their capabilities, exact command-line syntax, Python code examples, and solutions to the specific errors you encountered.

---

<a id="note-section-1"></a>

## 1. The Fundamental Truth About VBA Storage

Microsoft Office documents (`.xls`, `.xlsm`, `.docm`, `.pptm`) are **OLE Compound Files** (similar to a ZIP archive). The VBA code isn't stored as plain text; it's compiled and compressed into a binary stream called **`vbaProject.bin`**.

**Critical Insight:** The password you set in the VBA Project Properties (Tools > VBA Project Properties > Protection) **does not encrypt** this binary stream. It only toggles a flag in the file header that tells Excel to prompt for a password when a user tries to view the code via the GUI (Alt+F11). Python libraries read the binary stream directly, **completely bypassing the password**. This is why we can extract code from password-protected VBA projects without brute-forcing.

---

<a id="note-section-2"></a>

## 2. Tool 1: `oletools` (The Swiss Army Knife)

**Author:** Philippe Lagadec  
**Best for:** Security analysis, forensics, bulk extraction, and handling extremely obfuscated or malformed macros.

### 2.1 Installation
```bash
pip install oletools
```
*Note: Works with Python 3.6+ (no strict 3.10 requirement).*

### 2.2 Command-Line Interface (CLI) – The `olevba` tool

This is the most powerful single command for extracting VBA.

| Command | Description |
| :--- | :--- |
| `olevba my.xlsm` | Show basic metadata and raw macro streams. |
| `olevba my.xlsm -d` | **`-d` = Deobfuscate.** Attempts to decode packed or hex-string encoded macros. |
| `olevba my.xlsm -c` | Extract VBA source code only, with clear module separators (great for diffing). |
| `olevba my.xlsm --reveal` | Force decode even heavily obfuscated strings. |
| `olevba my.xlsm --results` | Show analysis results (suspicious keywords, IOCs, URLs). |
| `olevba my.xlsm -d > output.txt` | Save everything to a text file. |

**Example specific to your file:**
```bash
olevba my.xlsm -d > full_vba_dump.txt
```
This will give you the entire VBA project in one text file, including `TelegramHighLevel`, `CSVImportExport`, `draftSheetSubs`, `ThisWorkbook`, and all user forms.

### 2.3 Python API (`oletools.olevba`)

This is what we used to extract individual `.bas` files. The key lessons learned:

- **`VBA_Parser`** class is your entry point.
- **`detect_vba_macros()`** checks if VBA exists.
- **`extract_macros()`** returns a tuple. **Crucial:** Based on your debug output, this tuple contains **4 elements** in newer versions:
  ```python
  (file_path, stream_path, module_name, vba_source_code)
  ```
  *Earlier versions returned 3 elements; the 4th is the full internal path.*

**The Final Production Script (Tested and Working):**
```python
# extract_vba_oletools.py
import oletools.olevba as olevba
import os
import sys

def safe_filename(name):
    """Remove invalid filesystem characters."""
    invalid_chars = '<>:"/\\|?*'
    for c in invalid_chars:
        name = name.replace(c, '_')
    return name

def extract_all_modules(file_path, output_dir="extracted_vba"):
    """
    Extracts every VBA module into a separate .bas/.vba/.cls file.
    Handles both 3-tuple and 4-tuple returns from extract_macros().
    """
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        return

    os.makedirs(output_dir, exist_ok=True)
    parser = olevba.VBA_Parser(file_path)

    if not parser.detect_vba_macros():
        print("No VBA macros found in the file.")
        parser.close()
        return

    extracted_count = 0
    for item in parser.extract_macros():
        # SAFE UNPACKING LOGIC (Learned from debugging)
        if len(item) == 4:
            # Newer oletools (Python 3.9+)
            _, _, module_name, source_code = item
        elif len(item) == 3:
            # Legacy oletools
            _, _, source_code = item
            module_name = f"module_{extracted_count}"
        else:
            print(f"Warning: Unexpected tuple length {len(item)}. Skipping.")
            continue

        # Skip empty modules
        if not source_code or not source_code.strip():
            continue

        # Determine file extension
        if module_name.endswith('.cls'):
            ext = '.cls'
        elif module_name.endswith('.frm'):
            ext = '.frm'
        elif module_name.endswith('.vba') or module_name.endswith('.bas'):
            ext = os.path.splitext(module_name)[1] or '.bas'
        else:
            ext = '.bas'

        base = safe_filename(os.path.splitext(module_name)[0]) or f"module_{extracted_count}"
        filename = f"{base}{ext}"
        output_path = os.path.join(output_dir, filename)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(source_code)

        print(f"✅ Extracted: {filename} ({len(source_code)} chars)")
        extracted_count += 1

    parser.close()
    print(f"\n🎯 Extraction complete. Total modules: {extracted_count}")
    print(f"📁 Files saved in: {os.path.abspath(output_dir)}")

if __name__ == "__main__":
    # Usage: python extract_vba_oletools.py my.xlsm
    file = sys.argv[1] if len(sys.argv) > 1 else "my.xlsm"
    extract_all_modules(file)
```

### 2.4 Advanced Capabilities of `oletools`
- **`olebrowse`**: GUI to browse OLE files.
- **`oleid`**: Detect specific VBA identifiers (AutoOpen, Workbook_Open).
- **`rtfobj`**: Extract embedded objects from RTF files (useful for phishing analysis).
- **`olemap`**: View the OLE directory structure.

---

<a id="note-section-3"></a>

## 3. Tool 2: `pyOpenVBA` (The Programmatic Manipulator)

**Author:** BData Solutions  
**Best for:** Round-trip editing. You can extract, modify, and *re-inject* VBA code without ever opening Excel.

### 3.1 Installation & Requirements
```bash
pip install pyOpenVBA
```
**⚠️ Important:** This requires **Python 3.10 or higher** (you are currently on a lower version, which is why the import failed).

### 3.2 Capabilities
- Read VBA modules like a dictionary.
- Modify module code in memory.
- Write changes back to a new `.xlsm` file.
- Handles password-protected VBA projects seamlessly.

### 3.3 Usage Example
```python
# openvba_edit.py
from openvba import OpenVBA

def read_and_modify_vba(input_file, output_file="modified.xlsm"):
    with OpenVBA(input_file) as vba:
        print("Existing modules:", vba.modules)

        # Read a specific module (e.g., TelegramHighLevel)
        if "TelegramHighLevel" in vba.modules:
            code = vba["TelegramHighLevel"].read()
            print(f"Original code length: {len(code)}")

            # Modify the code (e.g., change a bot token or group ID)
            # new_code = code.replace("old_token", "new_token")
            # vba["TelegramHighLevel"].write(new_code)

        # Save to a new file
        vba.save(output_file)
        print(f"✅ Modified VBA saved to {output_file}")

if __name__ == "__main__":
    read_and_modify_vba("my.xlsm")
```

### 3.4 When to use `pyOpenVBA` vs `oletools`
| Feature | `oletools` | `pyOpenVBA` |
| :--- | :--- | :--- |
| **Extract code** | ✅ Yes | ✅ Yes |
| **Deobfuscation** | ✅ Yes (advanced) | ❌ Basic |
| **Analyze for malware** | ✅ Yes | ❌ No |
| **Modify/replace code** | ❌ No (read-only) | ✅ Yes |
| **Re-inject into a new file** | ❌ No | ✅ Yes |
| **Python version** | 3.6+ | 3.10+ |

---

<a id="note-section-4"></a>

## 4. Tool 3: `XlsxWriter` + `vba_extract.py` (The Binary Carrier)

**Best for:** Embedding an existing VBA binary into a freshly created `.xlsm` file without reading or modifying the code.

### 4.1 Extracting the Binary
```bash
python -m xlsxwriter.vba_extract my.xlsm
```
This generates `vbaProject.bin` in your current folder.

### 4.2 Embedding into a new Excel file
```python
import xlsxwriter

workbook = xlsxwriter.Workbook('new_report.xlsx', {'vba_project': 'vbaProject.bin'})
worksheet = workbook.add_worksheet()
worksheet.write('A1', 'Hello World')
workbook.close()
```
This creates a fully functional `.xlsm` file with all your original macros retained.

---

<a id="note-section-5"></a>

## 5. Tool 4: `msoffcrypto` (The Gatekeeper for Workbook Passwords)

This tool is relevant **only if your entire Excel file is password-protected to open** (not just VBA). Since your file opened fine, you don't need this, but it's good to know.

### 5.1 Installation
```bash
pip install msoffcrypto-tool
```

### 5.2 Decrypting a workbook to disk
```python
import msoffcrypto

def decrypt_file(encrypted_path, password, output_path):
    with open(encrypted_path, 'rb') as f:
        office = msoffcrypto.OfficeFile(f)
        office.load_key(password=password)
        with open(output_path, 'wb') as out:
            office.decrypt(out)
    print(f"✅ Decrypted to {output_path}")

decrypt_file("protected.xlsx", "mypassword", "unlocked.xlsx")
```

---

<a id="note-section-6"></a>

## 6. Comparison Matrix (At a Glance)

| Tool | Reads Protected VBA | Extracts Source | Deobfuscates | Writes/Re-injects | CLI | Python API |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **oletools** | ✅ Yes | ✅ Yes | ✅ Excellent | ❌ No | ✅ Yes | ✅ Yes |
| **pyOpenVBA** | ✅ Yes | ✅ Yes | ❌ Basic | ✅ Yes | ❌ No | ✅ Yes |
| **XlsxWriter** | ✅ Yes (binary) | ❌ No (raw bin only) | ❌ No | ✅ Yes (embed) | ✅ Yes | ✅ Yes |
| **msoffcrypto** | ❌ No (workbook only) | ❌ No | ❌ No | ✅ Yes (decrypt) | ❌ No | ✅ Yes |

---

<a id="note-section-7"></a>

## 7. Common Recipes / Use Cases

### 7.1 Extract all code to a single text file (for searching)
```bash
olevba my.xlsm -d > all_code.txt
grep "Telegram" all_code.txt  # Search for specific strings
```

### 7.2 Extract only a specific module
```python
import oletools.olevba as olevba

parser = olevba.VBA_Parser("my.xlsm")
if parser.detect_vba_macros():
    for item in parser.extract_macros():
        # Unpack as we learned (tuple of 4)
        _, _, module_name, code = item
        if "TelegramHighLevel" in module_name:
            print(code)
parser.close()
```

### 7.3 Backup all macros with timestamps
```python
# Add timestamp to the output directory
from datetime import datetime
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
extract_all_modules("my.xlsm", f"vba_backup_{timestamp}")
```

### 7.4 Remove a specific macro signature (Digital Signature breaking)
```python
# Use pyOpenVBA to write a blank signature or modify code
with OpenVBA("my.xlsm") as vba:
    # Modifying any code automatically invalidates the digital signature
    if "TelegramHighLevel" in vba.modules:
        code = vba["TelegramHighLevel"].read()
        # Add a harmless comment to break signature
        vba["TelegramHighLevel"].write("'Signature invalidated by script\n" + code)
    vba.save("unsigned_report.xlsm")
```

---

<a id="note-section-8"></a>

## 8. Troubleshooting Reference (Errors You Faced)

| Error | Cause | Solution |
| :--- | :--- | :--- |
| `unrecognized arguments: --deobfuscate` | Old `oletools` version or wrong flag. | Use `-d` instead of `--deobfuscate`. |
| `ModuleNotFoundError: No module named 'openvba'` | Package name is `pyOpenVBA` (case-sensitive). | `pip install pyOpenVBA` (requires Python 3.10+). |
| `ValueError: too many values to unpack (expected 3, got 4)` | Your `oletools` version returns 4 elements per macro item. | Use the safe unpacking logic (check `len(item)`). |
| `Empty files` (only module name) | You wrote `Element 2` (name) instead of `Element 3` (code). | Use the final script provided above (which correctly indexes `item[3]`). |

---

<a id="note-section-9"></a>

## 9. Pro Tips for Your Specific File (`my.xlsm`)

Based on your debug output, your file contains modules related to:
- **Telegram API integration** (`TelegramHighLevel`, `TelegramLowLevel`, `ConstTelegramGlobals`).
- **CSV Import/Export** – likely pulling data from external sources.
- **UI Forms** (`InputBoxRtlUserForm`, `OptionsUserForm`) – localized Arabic UI.
- **Report Sending** (`ReportSending`, `draftSheetSubs`).

If you are looking to **change the Telegram bot token**, look inside `ConstTelegramGlobals` or `TelegramLowLevel`. If you want to **change the group chat ID**, look inside `ConstGlobals`.

---

<a id="note-section-10"></a>

## 10. Conclusion

You now possess a complete toolkit to handle **any** VBA extraction or manipulation task using Python. 

- Use **`oletools`** for quick extraction, forensics, and deobfuscation (it's the most reliable, even on old Python versions).
- Use **`pyOpenVBA`** if you need to automate code changes and re-inject the modified VBA back into the file.
- Use **`XlsxWriter`** to carry the binary over to new files without re-typing code.
- Remember the golden rule: **VBA password protection is a myth against programmatic extraction**. 

If you need to adapt these scripts for batch processing hundreds of files, just wrap the `extract_all_modules` function in a `for file in os.listdir()` loop. 

Good luck with your project, and feel free to adapt these scripts however you see fit!
