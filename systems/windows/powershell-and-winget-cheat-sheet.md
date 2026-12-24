# PowerShell and winget cheat sheet

Windows PowerShell 5.1 ships with Windows 10 and 11. PowerShell 7 (`pwsh`) is a separate, newer install. Most commands below work in both. `winget` needs Windows 10 version 1809 or later and the App Installer package; Windows 7 and early Windows 10 builds do not have it. See [Windows 10 SSD installation notes](windows-10-ssd-installation-notes.md) for machine-specific limits.

## Files and text

| Goal | Command |
| --- | --- |
| List files | `Get-ChildItem` (aliases `ls`, `dir`) |
| Include hidden files, recurse | `Get-ChildItem -Force -Recurse` |
| Find by pattern | `Get-ChildItem -Recurse -Filter *.log` |
| Read a file | `Get-Content file.txt` |
| Follow a log | `Get-Content app.log -Wait -Tail 20` |
| Search text in files | `Select-String -Path *.py -Pattern "TODO"` |
| Copy, move, delete | `Copy-Item`, `Move-Item`, `Remove-Item` |
| Make a folder | `New-Item -ItemType Directory -Path build` |
| Hash a file | `Get-FileHash file.zip -Algorithm SHA256` |
| Zip and unzip | `Compress-Archive -Path dir -DestinationPath out.zip`, `Expand-Archive out.zip -DestinationPath dir` |

`Remove-Item -Recurse -Force` is irreversible. Add `-WhatIf` first to preview it.

## Pipelines and objects

PowerShell pipes objects, not text, so you can filter on properties:

```powershell
Get-Process | Where-Object CPU -gt 100 | Sort-Object CPU -Descending | Select-Object -First 5 Name, CPU, Id
Get-ChildItem -Recurse | Measure-Object Length -Sum
Get-Service | Where-Object Status -eq Running | Select-Object Name, DisplayName
```

Use `Get-Help Get-Process -Examples` and `Get-Command *service*` to discover commands. `Get-Member` shows the properties of whatever a command returns.

## Processes and services

| Goal | Command |
| --- | --- |
| List processes | `Get-Process` |
| Stop a process | `Stop-Process -Id 1234` or `Stop-Process -Name notepad` |
| List services | `Get-Service` |
| Start, stop, restart a service (administrator) | `Start-Service name`, `Stop-Service name`, `Restart-Service name` |
| Set a service to start automatically | `Set-Service name -StartupType Automatic` |
| Recent events | `Get-WinEvent -LogName System -MaxEvents 20` |

## Network

| Goal | Command |
| --- | --- |
| Test a TCP port | `Test-NetConnection -ComputerName example.com -Port 443` |
| Listening ports with process IDs | `Get-NetTCPConnection -State Listen` |
| Older equivalent | `netstat -ano` |
| IP configuration | `ipconfig /all` |
| DNS lookup | `Resolve-DnsName example.com` |
| Flush the DNS cache | `ipconfig /flushdns` |
| Trace a route | `tracert example.com` |
| Reset the network stack (administrator, then restart) | `netsh winsock reset`, `netsh int ip reset` |

Details of what each stage tells you are in the [network troubleshooting toolkit](../../networking/network-troubleshooting-toolkit.md).

## Environment variables and PATH

```powershell
$env:PATH                                   # current session
$env:MY_VAR = "value"                       # current session only
[Environment]::SetEnvironmentVariable("MY_VAR", "value", "User")   # persists for the user
```

New terminals see a persisted change; the current one does not. `setx` also persists, but it truncates values over 1024 characters, so do not use it to edit `PATH`. Edit `PATH` in **System Properties, Environment Variables** instead.

## Execution policy and scripts

If activation scripts such as a Python virtual environment's `Activate.ps1` are blocked:

```powershell
Get-ExecutionPolicy -List
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

`RemoteSigned` runs local scripts and requires signatures on downloaded ones. It is a safety net, not a security boundary. Do not set `Unrestricted` globally.

## winget

| Goal | Command |
| --- | --- |
| Search | `winget search git` |
| Show details | `winget show Git.Git` |
| Install | `winget install --id Git.Git -e` |
| List installed | `winget list` |
| Show available updates | `winget upgrade` |
| Update one / everything | `winget upgrade --id Git.Git`, `winget upgrade --all` |
| Uninstall | `winget uninstall --id Git.Git` |
| Export / import a set of apps | `winget export -o apps.json`, `winget import -i apps.json` |

Use `-e` (exact) with `--id` so a partial match does not install a different package. Review a package's publisher in `winget show` before installing.

## Repair and diagnostics (administrator)

```powershell
sfc /scannow                                       # repair protected system files
DISM /Online /Cleanup-Image /RestoreHealth         # repair the component store
chkdsk C: /scan                                    # online disk scan
Get-PhysicalDisk | Select-Object FriendlyName, HealthStatus
```

Run `DISM` first if `sfc` reports corruption it cannot fix. Disk-level problems on dual-boot machines are covered in [Windows 10 OOBE and dual-boot recovery](windows-10-oobe-and-dual-boot-recovery.md).

Related: [Python environments in VS Code](../../ide/python-environments-and-testing-in-vscode.md). [Windows index](README.md)

## Saved network reset sequence

Run as administrator, then restart. It clears Winsock and IP settings.

```bat
netsh winsock reset
netsh int ip reset
ipconfig /release
ipconfig /renew
ipconfig /flushdns
```

Saved article, not verified: [a remote desktop tool](https://www.xda-developers.com/remote-desktop-tool-teamviewer-on-steroids-i-can-not-recommend-it-enough/).
