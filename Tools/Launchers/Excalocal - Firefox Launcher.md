---
title: Excalocal - Firefox Launcher
updated: 2026-10-11 15:55:40Z
created: 2026-10-11 15:55:40Z
---

# Excalocal - Firefox Launcher

```bat
@echo off
setlocal

:: 1. SET VARIABLES FOR FIREFOX
set "BROWSER=firefox.exe"
set "URL=http://127.0.0.1:3030/"

:: 2. AGGRESSIVELY KILL ANY PROCESS RUNNING ON PORT 3030
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :3030') do (
    taskkill /f /pid %%a >nul 2>&1
)

:: 3. LAUNCH EXCALOCAL SILENTLY IN THE BACKGROUND
echo Starting a single instance of Excalidraw server...
start /b cmd /c "npx excalocal" >nul 2>&1

:: 4. PAUSE TO LET PORT 3030 SPIN UP
timeout /t 3 /nobreak > nul

:: 5. LAUNCH FIREFOX NATIVELY
echo Opening Firefox...
start "" "%BROWSER%" "%URL%"

exit
```
