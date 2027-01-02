---
title: Termux Encyclopedia - Termux:API and hardware
---

# Termux encyclopedia — Termux:API and hardware

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

Reaching the phone's own hardware — camera, sensors, clipboard, notifications, SMS, torch — from the shell, and the permission rules that decide whether it works.

Part of the [Termux encyclopedia](termux-encyclopedia.md). The text below is the original reference, unchanged; each file ends with a **current practice** section written in January 2027.

## In this volume

- Part 5: Termux:API – The Definitive Hardware Integration Guide

---

## Part 5: Termux:API – The Definitive Hardware Integration Guide

### 5.1 Installation and Setup

1. Install the Termux:API app from F-Droid or GitHub.
2. Install the package: pkg install termux-api.
3. Grant permissions when prompted (e.g., for camera, location, microphone).

### 5.2 Complete Command Reference with Usage Examples

#### 5.2.1 Battery and Power

Command Description Example Output
termux-battery-status JSON with level, health, temperature. {"level": 85, "health": "GOOD", "temperature": 28.5}
termux-brightness <0-255> Set screen brightness. termux-brightness 200

Script Example: Low Battery Notification

```bash
#!/bin/bash
level=$(termux-battery-status | jq '.percentage')
if [ $level -lt 20 ]; then
    termux-notification --title "Battery Low" --content "Please charge now!" --priority high
fi
```

#### 5.2.2 Camera and Images

Command Description
termux-camera-photo -c 0 photo.jpg Take photo with rear camera (0) or front (1).
termux-camera-info Show camera capabilities (resolutions, flash support).

Script Example: Timelapse Photos

```bash
#!/bin/bash
for i in {1..100}; do
    termux-camera-photo -c 0 timelapse_$(date +%Y%m%d_%H%M%S).jpg
    sleep 5
done
```

#### 5.2.3 Clipboard Operations

Command Description
termux-clipboard-set "text" Copy text to clipboard.
termux-clipboard-get Get text from clipboard.

Alias Setup:

```bash
alias cpy='termux-clipboard-set'
alias pst='termux-clipboard-get'
```

#### 5.2.4 Location and GPS

Command Description
termux-location Get current location (JSON with latitude, longitude, altitude, accuracy).

Script Example: Save Location Every Hour

```bash
#!/bin/bash
while true; do
    termux-location > ~/location_$(date +%Y%m%d_%H%M%S).json
    sleep 3600
done
```

#### 5.2.5 SMS and Telephony

Command Description
termux-sms-list List SMS messages (JSON).
termux-sms-send -n 123456789 "Hello" Send an SMS.
termux-telephony-deviceinfo Get device info (IMEI, SIM status).
termux-call-log List call history.

Script Example: SMS Backup

```bash
#!/bin/bash
termux-sms-list > ~/sms_backup_$(date +%Y%m%d).json
```

(Note: Requires permission to read SMS.)

#### 5.2.6 Audio and Microphone

Command Description
termux-microphone-record -f output.aac -d 10000 Record for 10 seconds.
termux-tts-speak "Hello World" Text-to-speech.
termux-speech-to-text Convert speech to text (returns JSON).

Script Example: Voice Note Saver

```bash
#!/bin/bash
termux-tts-speak "Speak now"
termux-microphone-record -f note.aac -d 5000
termux-tts-speak "Recording saved"
```

#### 5.2.7 Notifications and Toasts

Command Description
termux-notification --title "Title" --content "Message" Show notification.
termux-toast "Message" Show a short toast message.
termux-notification-remove Remove a specific notification.

Example with Button:

```bash
termux-notification --title "Backup" --content "Run backup?" --button1 "Yes" --button1-action "bash ~/backup.sh"
```

#### 5.2.8 WiFi and Network

Command Description
termux-wifi-connectioninfo Current WiFi connection details.
termux-wifi-scaninfo Scan for available WiFi networks.

Script Example: WiFi Status Check

```bash
#!/bin/bash
ssid=$(termux-wifi-connectioninfo | jq '.ssid')
if [ "$ssid" == '"Home"' ]; then
    termux-notification --title "WiFi" --content "Connected to Home network."
fi
```

#### 5.2.9 Sensors and Vibration

Command Description
termux-vibrate -d 500 Vibrate for 500 ms.
termux- infrared (If supported) IR blaster control.
termux-fingerprint Authenticate with fingerprint.

#### 5.2.10 Storage and File Management

Command Description
termux-storage-get Open a file picker and return the selected file path.
termux-media-scan Trigger the Android media scanner (makes downloaded files appear in gallery).

Script Example: Download and Scan

```bash
#!/bin/bash
yt-dlp -f best "URL" -o ~/storage/downloads/video.mp4
termux-media-scan ~/storage/downloads/video.mp4
```

#### 5.2.11 Dialogs and User Input

Command Description
termux-dialog -t "Title" -i "Input" Show an input dialog.
termux-dialog -t "Pick Date" -d Show a date picker.
termux-dialog -t "Options" -c "Option1,Option2" Show a spinner/checkbox.

Script Example: Get User Input

```bash
#!/bin/bash
name=$(termux-dialog -t "Enter your name" -i "" | jq '.text' -r)
termux-tts-speak "Hello, $name"
```

---


## Current practice: every API call has two halves

*Added January 2027, checked against the Termux:API package list and Android 12–15 permission behaviour.*

### The two halves

`termux-battery-status` is not a shell builtin; it is a client that asks the **Termux:API app** to read a value and prints the JSON it gets back. So every command in this part requires *both*:

```bash
# 1. the app, installed from F-Droid with the same signing key as Termux
# 2. the package, providing the command-line clients
pkg install termux-api
```

When only one half is present the behaviour is not an error message — it is a **hang**, usually 30–60 seconds, then nothing or an empty result. That single symptom accounts for most "Termux:API doesn't work" reports:

| Symptom | Likely cause |
| --- | --- |
| Command hangs, then returns nothing | Termux:API app not installed, or installed from Play (key mismatch) |
| `Permission denied` / empty JSON | Android runtime permission for that feature not granted to the Termux:API app |
| Works while the screen is on, fails when locked | Background restriction, or the API app was frozen by the OEM battery manager |
| Works for one call, then stops | Phantom-process killer reaping the API app; set battery to Unrestricted |

Grant permissions in **Android Settings → Apps → Termux:API → Permissions**. They are per-feature (Camera, Location, Microphone, SMS, Contacts, Storage) and Android will not prompt for all of them on demand — some must be granted by hand before the first call.

### The commands worth knowing

All of these print JSON, which means `jq` is not optional:

```bash
pkg install jq

termux-battery-status | jq '{percentage, temperature, status}'
termux-wifi-connectioninfo | jq '{ssid, link_speed_mbps}'
termux-sensor -l                                  # list sensors
termux-sensor -s "accelerometer" -n 5             # 5 readings, then exit
termux-location -p network                        # gps | network | passive
termux-notification --title "Build" --content "Done" --priority high
termux-toast "hello"
termux-clipboard-set "text" && termux-clipboard-get
termux-torch on                                    # and: off
termux-vibrate -d 200
termux-camera-photo -c 0 /sdcard/dcim/photo.jpg    # needs the Camera permission
termux-sms-list -l 5                               # needs the SMS permission
termux-tts-speak "Hello from Termux"
```

`termux-notification` is the piece that makes everything else usable: a notification with `--ongoing` and an action button turns a background job into something you can see and cancel from the lock screen.

```bash
termux-notification --id job1 --title "Encoding" --content "0%" --ongoing
termux-notification --id job1 --title "Encoding" --content "42%" --ongoing
termux-notification-remove job1
```

### Sensors stop when the screen goes off

This is an Android rule, not a Termux bug. On Android 9+ (and strictly on 12+), sensor sampling from a background app is throttled or suspended. A script that logs the accelerometer every second will produce a clean, unbroken dataset while you watch it and a gap-filled one the moment the screen locks.

The pattern that works:

```bash
termux-wake-lock
termux-notification --id logger --title "Logging" --content "sensors active" --ongoing
termux-sensor -s "accelerometer,gyroscope" -n 100000 > ~/data/imu-$(date +%s).jsonl
termux-notification-remove logger
termux-wake-unlock
```

Plus battery optimisation set to **Unrestricted** for both Termux and Termux:API. Without that, the wake lock delays the kill rather than preventing it.

### The privacy surface is real

These commands are genuinely powerful, and a few of them should make you pause:

- **`termux-clipboard-get`** reads whatever the user last copied — including passwords from a password manager if it did not clear the clipboard. Never log it.
- **`termux-sms-list`** and `termux-sms-send` read and send messages. On a shared or handed-down device, uninstall Termux:API when you are done rather than leaving the permission granted.
- **`termux-camera-photo`** works with the screen off, silently, once the permission is granted. That is a capability worth knowing exists on any device where you have installed it.
- **`termux-location`** is a background location source. Some jurisdictions treat continuous collection as regulated processing; the phone's OS-level permission dialog is the consent boundary, and it is coarse.

The security model here is the Android one: the *app* holds the permissions, and any script running in Termux inherits them. A malicious script piped into `bash` therefore gets the camera, the clipboard and the SMS inbox. That is the strongest argument in this whole guide for not running `curl | bash` from an untrusted URL — see [AI, emulation and security](termux-encyclopedia-07-ai-emulation-and-security.md).

### Combining API calls into something useful

A daily-driver example, a battery-aware backup that notifies on completion:

```bash
#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
batt=$(termux-battery-status | jq -r .percentage)
if [ "$batt" -lt 20 ]; then
  termux-toast "Backup skipped: battery ${batt}%"
  exit 0
fi
termux-wake-lock
tar czf /sdcard/backup/home-$(date +%F).tgz -C ~ .
termux-wake-unlock
termux-notification --title "Backup" --content "$(du -h /sdcard/backup/home-$(date +%F).tgz | cut -f1)"
```

That script uses four different API surfaces (battery, toast, wake lock, notification) and is the shape almost every useful Termux automation takes.

---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux](README.md)
