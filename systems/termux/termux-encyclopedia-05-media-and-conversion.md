---
title: Termux Encyclopedia - media and conversion
---

# Termux encyclopedia — media and conversion

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

ffmpeg, yt-dlp and image tooling on a phone: what works, what is slow, and where the files live.

Part of the [Termux encyclopedia](termux-encyclopedia.md). The text below is the original reference, unchanged; each file ends with a **current practice** section written in January 2027.

## In this volume

- Part 8: Multimedia – Downloading, Converting, and Editing

---

## Part 8: Multimedia – Downloading, Converting, and Editing

### 8.1 yt-dlp: The Universal Downloader

```bash
pkg install yt-dlp

# Download best quality video+audio
yt-dlp -f best "https://www.youtube.com/watch?v=VIDEO_ID"

# Download audio-only (MP3)
yt-dlp -x --audio-format mp3 "URL"

# Download a specific format
yt-dlp -f "bestvideo[height<=1080]+bestaudio" "URL"

# Download an entire playlist
yt-dlp -f best --playlist-start 1 --playlist-end 10 "PLAYLIST_URL"

# Download subtitles
yt-dlp --write-subs --write-auto-subs --sub-lang en "URL"

# Extract to a specific folder
yt-dlp -o "~/storage/downloads/%(title)s.%(ext)s" "URL"
```

### 8.2 FFmpeg: The Multimedia Swiss Army Knife

```bash
pkg install ffmpeg

# Extract audio from video
ffmpeg -i input.mp4 -vn -acodec copy audio.aac

# Convert video to GIF
ffmpeg -i input.mp4 -vf "fps=10,scale=320:-1" output.gif

# Resize video
ffmpeg -i input.mp4 -vf scale=640:480 output.mp4

# Change frame rate
ffmpeg -i input.mp4 -r 30 output.mp4

# Record screen (Android)
ffmpeg -f android_camera -i 0 -t 10 output.mp4

# Record radio stream
ffmpeg -i http://stream.url -t 3600 -c copy recording.mp3

# Concatenate multiple videos
ffmpeg -f concat -i filelist.txt -c copy output.mp4

# Add a watermark
ffmpeg -i input.mp4 -i watermark.png -filter_complex "overlay=10:10" output.mp4

# Extract a specific frame
ffmpeg -i input.mp4 -ss 00:01:00 -vframes 1 frame.jpg
```

### 8.3 ImageMagick: Image Editing and Manipulation

```bash
pkg install imagemagick

# Convert between formats
convert input.png output.jpg

# Resize an image (50%)
convert large.jpg -resize 50% small.jpg

# Resize to exact dimensions
convert input.jpg -resize 800x600! output.jpg

# Batch resize all PNG files
mogrify -resize 800x800 *.png

# Convert PDF to image
convert input.pdf output.jpg

# Create a collage
convert image1.jpg image2.jpg +append horizontal.jpg

# Create a GIF from images
convert -delay 100 -loop 0 frame*.jpg animation.gif

# Invert colors
convert input.jpg -negate output.jpg

# Apply a filter (blur)
convert input.jpg -blur 0x8 blurred.jpg
```

### 8.4 Exiftool: Metadata Management

```bash
pkg install exiftool

# View all metadata
exiftool photo.jpg

# Remove all EXIF data (privacy)
exiftool -all= photo.jpg

# Add copyright information
exiftool -Copyright="Your Name" photo.jpg

# Set GPS coordinates
exiftool -GPSLatitude=37.7749 -GPSLongitude=-122.4194 photo.jpg

# Batch remove metadata
exiftool -all= *.jpg
```

### 8.5 Audio Players and Converters

Tool Install Purpose
cmus pkg install cmus Terminal music player.
mpv pkg install mpv Video player that supports audio.
moc pkg install moc Music on Console.
ncspot pkg install ncspot Spotify client (requires premium).
sox pkg install sox Sound exchange – audio processing.

---


---


## Current practice: expect heat, and plan for it

*Added January 2027; flags verified against the ffmpeg and yt-dlp documentation as shipped by `pkg`.*

### The stack

```bash
pkg install ffmpeg imagemagick sox opus-tools lame
pip install -U yt-dlp          # or: pkg install yt-dlp, which tracks the release less closely
```

`yt-dlp` is worth installing through `pip` rather than `pkg` precisely because it needs to be current: extractors break when a site changes, and `yt-dlp -U` on the packaged version often fails because `$PREFIX` is not writable by the update mechanism. `pip install -U yt-dlp` is the reliable update path, and running it weekly is the maintenance cost of the tool.

### ffmpeg flags that make sense on a phone

```bash
# re-encode to a web-friendly H.264 file, fast preset, sane quality
ffmpeg -i in.mp4 -c:v libx264 -preset veryfast -crf 23 -c:a aac -b:a 128k out.mp4

# remux without touching the streams: seconds, no quality loss, no heat
ffmpeg -i in.mkv -c copy out.mp4

# cut from 00:01:30 for 45 seconds, without re-encoding
ffmpeg -ss 00:01:30 -i in.mp4 -t 45 -c copy clip.mp4

# audio only
ffmpeg -i in.mp4 -vn -c:a libopus -b:a 96k out.opus

# progress as machine-readable lines instead of a spinner
ffmpeg -nostats -progress pipe:1 -i in.mp4 -c:v libx264 -preset veryfast out.mp4
```

Four decisions that matter more than the flags:

- **`-c copy` whenever the container allows it.** A remux takes seconds and produces no heat; a re-encode of a 20-minute video takes tens of minutes and makes the phone uncomfortably warm.
- **`-preset veryfast` or `ultrafast`.** `slow` exists to save bitrate on a server; on a phone it just takes four times as long for a marginal size gain.
- **`-threads 2`.** Encoders will happily use all cores until the SoC throttles, at which point throughput *drops*. Two threads runs cooler and often finishes sooner.
- **Hardware encoders are not worth chasing.** `h264_mediacodec` exists on some devices and is faster, but its quality-per-bitrate is poor and it is inconsistent across vendors. Use it only for real-time transcoding, not for files you will keep.

### Heat, battery and the wake lock

Android will throttle a hot phone, and the phantom-process killer will remove a background encoder, both without an error message you can see. The pattern:

```bash
termux-wake-lock
termux-notification --id enc --title "ffmpeg" --content "started" --ongoing
ffmpeg -nostats -progress pipe:1 -i in.mp4 -c:v libx264 -preset veryfast -threads 2 out.mp4
termux-notification-remove enc
termux-wake-unlock
```

Watch the thermal state rather than guessing:

```bash
termux-battery-status | jq '{temperature, percentage, status}'
```

Above roughly 42 °C the device starts throttling; above 45 °C it may shut encoding down. Encoding in batches of ten minutes with pauses between them finishes faster than one long run at half speed.

### Where the files go

Shared storage (`/sdcard`, `~/storage/shared`) is mounted through a FUSE layer that is **much slower** than the app's private storage, and it enforces permissions that break some tools. So: read and write intermediates in `~`, and move the finished file at the end.

```bash
ffmpeg -i ~/storage/downloads/in.mp4 -c:v libx264 -preset veryfast ~/out.mp4
mv ~/out.mp4 ~/storage/shared/Movies/out.mp4
```

Doing it the other way round — encoding straight onto `/sdcard` — can double the time and, worse, leave a truncated file when the process is killed.

Space is the other constraint: `df -h ~` shows the private partition (typically a few GB), and a temporary encode of a long video can need more than the output. `ffmpeg -y` overwrites silently, so check before you start.

### yt-dlp in practice

```bash
# best single file that will play everywhere
yt-dlp -f "bv*+ba/b" --merge-output-format mp4 -o "~/storage/shared/Movies/%(title)s.%(ext)s" URL

# a playlist is a trap: this is one video, the URL notwithstanding
yt-dlp --no-playlist URL

# audio only, converted
yt-dlp -x --audio-format opus --audio-quality 0 URL

# age-restricted / login-gated: export cookies from a browser and pass them
yt-dlp --cookies ~/cookies.txt URL
```

`--no-playlist` should be in an alias. A URL that contains a `list=` parameter will otherwise download hundreds of videos onto a phone with 4 GB free.

### Image and audio work

```bash
# resize every JPEG in a directory in place, only shrinking
magick mogrify -resize '1600x1600>' -quality 82 *.jpg

# strip EXIF (location, device) before sharing
magick mogrify -strip *.jpg

# a contact sheet of a video, one frame every 30 s
ffmpeg -i in.mp4 -vf "fps=1/30,scale=320:-1,tile=4x4" -frames:v 1 ~/sheet.png

# normalise loudness for a podcast
ffmpeg -i in.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:a libopus out.opus

sox in.wav out.wav trim 0 30 fade 0 1 0.5
```

ImageMagick's `mogrify` edits in place; on a phone that means a mistake is unrecoverable unless the originals are in Git or on `/sdcard`. Copy first, or use `-path` to write elsewhere.

### What is simply too slow

Honest limits, so you do not plan around them: 4K transcoding of long files, multi-hour batches, anything with `-preset slow`, video stabilisation, and neural upscaling. Those are laptop or server jobs. What a phone does well: remuxing, trimming, compression of short clips, audio conversion, bulk image resizing, and downloading media to watch offline.

---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux](README.md)
