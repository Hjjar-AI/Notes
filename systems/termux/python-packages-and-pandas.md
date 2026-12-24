---
title: Python Packages and pandas
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Python Packages and pandas


## 🧭 Final Comprehensive Guide – Installing pandas (and other Python packages) on Termux

This guide consolidates everything we’ve discussed and gives you a **clear, step‑by‑step path** to get `pandas` working on your Termux installation.  
It also covers how to safely manage Python versions, handle missing compilers, and avoid the frustrating build errors you’ve encountered.

---

### 📌 1. Understanding the Problem

- Your device runs **Termux** on Android (architecture `aarch64`).  
- The default Python package (`python`) is **version 3.14** – this is a **development release** and not yet officially supported by `numpy` and `pandas` when building from source.  
- Building `numpy`/`pandas` from source requires a **Fortran compiler** (`gfortran`) – but Termux’s main repository **does not** provide a `gfortran` package by default (the `gcc` package is replaced by `libllvm`, and Clang is the primary compiler).  
- Without `gfortran`, the build fails. Even if you had it, Python 3.14 introduces C‑API changes that cause compilation errors (e.g., missing `cpowf`, `cpowl` declarations).  

**The simplest, most reliable solution** is to install **pre‑compiled** versions of `numpy` and `pandas` directly from Termux’s package repository – these are already built for your architecture and work with the default Python 3.14 without any compilation.

---

### ✅ 2. Recommended Solution – Install Pre‑Built Packages

This method is **fast, safe, and guaranteed to work** on Termux.

#### 🔧 Step‑by‑step

1. **Update the package lists**  
   ```bash
   pkg update
   ```
   This ensures you get the latest available versions.

2. **Install `numpy` and `pandas`**  
   ```bash
   pkg install python-numpy python-pandas
   ```
   - This will also install any required dependencies automatically.
   - The packages are installed **system‑wide** for the default Python interpreter (the one invoked by `python`).

3. **Verify the installation**  
   ```bash
   python -c "import numpy, pandas; print(numpy.__version__, pandas.__version__)"
   ```
   You should see version numbers printed without errors.

4. **Use `pip` to install other pure‑Python packages**  
   For packages that don’t require compilation (e.g., `flask`, `django`, `requests`), you can use `pip` normally:
   ```bash
   pip install flask django
   ```
   > **Note**: `pip` is already installed (you saw `python-pip` installed earlier). If you ever lose it, reinstall with `pkg install python-pip`.

#### 🔁 (Optional) Making `python` and `pip` point to the default installation  
If you uninstalled Python 3.14 earlier and now have it back, the `python` command should already point to it.  
To confirm, run:
```bash
which python   # Should be /data/data/com.termux/files/usr/bin/python
python --version   # Should be 3.14.x
```
If you want to keep Python 3.13 as an **additional** version, see the next section.

---

### 🐍 3. Using Python 3.13 Alongside the Default

If you need Python 3.13 for other projects (that don’t require compiled extensions), you can install it **alongside** Python 3.14.

```bash
pkg install python3.13
```

Now you have two interpreters:
- `python` → 3.14 (with `numpy` and `pandas` available via `pkg install`)
- `python3.13` → 3.13 (no compiled packages, but you can install pure‑Python packages with `python3.13 -m pip`)

**To install pure‑Python packages for 3.13**:
```bash
python3.13 -m pip install flask django
```

**If you want `numpy`/`pandas` inside Python 3.13**, you would have to build them from source – which is **not recommended** due to the compiler issues.  
The **only workable way** is to install `gfortran` and perhaps downgrade the compiler warnings – this is advanced and may still fail. (See Section 5 for details, but proceed with caution.)

---

### 🛠️ 4. Installing Fortran Compiler (Advanced – Only if You Must Build)

If you *absolutely* need to build `numpy`/`pandas` for Python 3.13, you’ll need a Fortran compiler. Since `pkg install gfortran` fails, try this:

1. **Change to a different mirror** that might offer `gfortran`:
   ```bash
   termux-change-repo
   ```
   - Select a mirror (e.g., the official `https://packages.termux.org/apt/termux-main`).
   - After changing, run `pkg update` again.

2. **Search for `gfortran`**:
   ```bash
   pkg search gfortran
   ```
   If it appears, install it:
   ```bash
   pkg install gfortran
   ```

3. If still not found, install `gcc` from a third‑party repository (e.g., `x11` or `root`). This is **not guaranteed** – you can try:
   ```bash
   pkg install gcc-13   # or gcc-12
   ```
   Some users compile `gfortran` themselves, but that’s out of scope.

4. **Install build dependencies** for NumPy:
   ```bash
   pkg install cmake ninja clang binutils make openblas pkg-config
   ```

5. **Set environment variables** to suppress the implicit‑function‑declaration error (temporary hack):
   ```bash
   export CFLAGS="-Wno-implicit-function-declaration"
   ```

6. **Install pandas for Python 3.13**:
   ```bash
   python3.13 -m pip install --no-cache-dir pandas
   ```

**⚠️ Warning**: This may still fail due to other incompatibilities with Python 3.14’s header files. The **recommended approach remains Section 2**.

---

### 🧩 5. Troubleshooting Common Issues

| Problem | Solution |
|---------|----------|
| `pip` not found after uninstalling Python | Reinstall with `pkg install python-pip` – this pulls in the default Python. |
| `pkg install python-pandas` fails with “Unable to locate package” | Run `pkg update` first. If still missing, the mirror may not have it – change mirror with `termux-change-repo`. |
| Import error: `libopenblas.so.0` not found | Install OpenBLAS: `pkg install openblas` (it’s often installed as a dependency, but manually installing can help). |
| Disk space issues | Building from source consumes a lot of space. Use `pkg install` to avoid that. |
| Python 3.13 `pip` installs packages but they conflict with system packages | Use a virtual environment inside Python 3.13: `python3.13 -m venv myenv` and activate it. |
| Want to remove Python 3.14 completely and use 3.13 as default | Uninstall `python` with `pkg uninstall python` – but this may break many Termux tools. Instead, keep both and use `python3.13` explicitly. |

---

### 📋 6. Summary of Recommended Commands

Here’s the **minimal set** of commands to get a fully working `pandas` environment in Termux:

```bash
# 1. Update repos
pkg update

# 2. Install pre‑built numpy and pandas
pkg install python-numpy python-pandas

# 3. Install any other pure‑Python packages you need
pip install flask django requests

# 4. Test everything
python -c "import pandas as pd; print(pd.__version__)"
```

That’s it – no compilation, no compiler hassles.

---

### 📌 7. Final Advice

- **Stick to the default Python (3.14)** for data science tasks – the pre‑built packages are tested and maintained by the Termux community.  
- **Use `python3.13`** only for projects that require that specific version, and keep in mind that compiled extensions will not be available.  
- **Do not attempt to build `numpy`/`pandas` from source** unless you have a compelling reason and are comfortable with debugging compiler errors.  
- **Keep your Termux installation updated**: regularly run `pkg upgrade` to get security and compatibility fixes.

---

### ✨ You’re all set!

You now have a working `pandas` on Termux, with `pip` ready for additional packages. If you run into any new issues, feel free to ask – but with this guide, you should be up and running in minutes.

## Saved installation and version-check snippet

```bash

          # Should show 3.13.x
             # Should show pip for Python 3.13
python -c "import pandas; print(pandas.__version__)"   # After installation




# 1. Update your package lists
pkg update

# 2. Install NumPy and pandas (pre‑compiled)
pkg install python-numpy python-pandas

# 3. Test
python -c "import pandas; print(pandas.__version__)"
```
