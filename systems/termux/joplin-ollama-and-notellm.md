---
title: Joplin, Ollama, and NoteLLM
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Joplin, Ollama, and NoteLLM

## Contents

- [What You'll Achieve](#note-section-1)
- [Prerequisites](#note-section-2)
- [Step 1: Set Up Termux](#note-section-3)
- [Step 2: Install Ollama](#note-section-4)
- [Step 3: Download the AI Model](#note-section-5)
- [Step 4: Configure Ollama for Mobile (Critical!)](#note-section-6)
- [Step 5: Install Joplin](#note-section-7)
- [Step 6: Install NoteLLM Plugin](#note-section-8)
- [Step 7: Configure NoteLLM](#note-section-9)
- [Step 8: Test the Connection](#note-section-10)
- [Step 9: Using NoteLLM Effectively on Mobile](#note-section-11)
- [Troubleshooting](#note-section-12)
- [Tips & Best Practices](#note-section-13)
- [Summary](#note-section-14)
- [Final Notes](#note-section-15)


This guide walks you through the entire process of setting up a fully local, privacy-preserving AI assistant inside Joplin on your Android phone. No cloud, no API costs, no data leaving your device.

---

<a id="note-section-1"></a>

## What You'll Achieve

By the end of this guide, you'll have:
- A local LLM (Qwen2.5-0.5B) running on your phone via Ollama in Termux
- The NoteLLM plugin installed in Joplin, connected to your local model
- The ability to **edit your notes inline** with AI — summarize, rewrite, expand, or fix grammar directly in your notes

---

<a id="note-section-2"></a>

## Prerequisites

- An Android phone (ARM64) with at least **4GB RAM** (3.6GB usable reported in testing)
- **~1GB free storage** (the model is ~522MB)
- A stable Wi-Fi connection for initial downloads
- Patience — some steps involve downloading large files

---

<a id="note-section-3"></a>

## Step 1: Set Up Termux

Termux is a terminal emulator for Android that gives you a Linux-like environment.

### 1.1 Install Termux
- Download Termux from **F-Droid** (recommended) or GitHub
- **Important**: Avoid the Play Store version — it's outdated

### 1.2 Update and prepare Termux
Open Termux and run:

```bash
pkg update && pkg upgrade -y
```

Grant storage permissions when prompted:

```bash
termux-setup-storage
```

### 1.3 Install essential tools

```bash
pkg install git nodejs-lts python wget -y
```

---

<a id="note-section-4"></a>

## Step 2: Install Ollama

### 2.1 Install Ollama via Termux package

The simplest method — install directly from the Termux repository:

```bash
pkg install ollama -y
```

This installs Ollama version 0.31.1 or newer.

### 2.2 Alternative: Install the Termux-optimized fork (optional)

For better performance on Android, you can use the community fork:

```bash
npm install -g @mmmbuto/ollama-termux@latest
ollama-termux
```

This version includes:
- CPU thread tuning for mobile devices
- Memory heuristics and context limits optimized for phones
- Vulkan GPU acceleration support (if your device supports it)

### 2.3 Start Ollama for the first time

```bash
ollama serve &
```

The `&` runs it in the background so you can keep using the terminal.

### 2.4 Verify it's running

```bash
curl http://127.0.0.1:11434/api/tags
```

You should see `{"models":[]}` (empty list) — this means the server is alive.

---

<a id="note-section-5"></a>

## Step 3: Download the AI Model

We'll use **Qwen2.5-0.5B-Instruct** — a lightweight model that runs well on phones.

### 3.1 Pull the model from Hugging Face

Ollama supports pulling GGUF models directly from Hugging Face:

```bash
ollama run hf.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF:Q5_K_M
```

This command:
1. Downloads the ~522MB model file
2. Loads it into memory
3. Opens an interactive chat

### 3.2 Exit the chat

Type `/bye` or press `Ctrl+D` to exit.

### 3.3 Verify the model is installed

```bash
ollama ls
```

You should see:
```
NAME                                            ID              SIZE      MODIFIED
hf.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF:Q5_K_M    b7e5c8a63fd5    522 MB    4 hours ago
```

### 3.4 (Optional) Create a shorter alias for the model

```bash
ollama cp hf.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF:Q5_K_M qwen-small
```

Now you can refer to it as `qwen-small` in configurations.

---

<a id="note-section-6"></a>

## Step 4: Configure Ollama for Mobile (Critical!)

This is the **most important step** — without it, Joplin on mobile won't be able to talk to Ollama due to CORS (Cross-Origin Resource Sharing) restrictions.

### 4.1 Stop any running Ollama server

```bash
pkill ollama
```

### 4.2 Set the CORS environment variable

```bash
export OLLAMA_ORIGINS="*"
```

This tells Ollama to accept requests from any origin.

### 4.3 Restart Ollama with CORS enabled

```bash
ollama serve &
```

### 4.4 Make the setting permanent (optional)

Add this to your `~/.bashrc` so you don't have to type it every time:

```bash
echo 'export OLLAMA_ORIGINS="*"' >> ~/.bashrc
source ~/.bashrc
```

Now every new Termux session will have CORS enabled automatically.

### 4.5 Test the connection

```bash
curl -X POST http://127.0.0.1:11434/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "model": "hf.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF:Q5_K_M",
    "messages": [{"role": "user", "content": "Hello"}],
    "stream": false
  }'
```

You should get a JSON response with the model's reply. If you see this, Ollama is working correctly.

---

<a id="note-section-7"></a>

## Step 5: Install Joplin

### 5.1 Download Joplin
- Get Joplin from the **official website** or **F-Droid**
- Version 3.2 or newer is required for NoteLLM

### 5.2 Open Joplin and set up your account
- Create a local notebook or sync with your preferred cloud service
- The AI features work with both local and synced notes

---

<a id="note-section-8"></a>

## Step 6: Install NoteLLM Plugin

### 6.1 Open the plugin marketplace
- In Joplin, go to **Settings → Plugins** (or **Tools → Options → Plugins** on desktop)
- Search for **NoteLLM**

### 6.2 Install the plugin
- Tap **Install** next to NoteLLM
- Restart Joplin when prompted

**Note**: On mobile, some plugin features are still under development. The inline editing features work, but the full chat interface may be limited.

---

<a id="note-section-9"></a>

## Step 7: Configure NoteLLM

This is where everything comes together.

### 7.1 Open NoteLLM settings
- Go to **Settings → NoteLLM** (or find it in the plugin list and tap the gear icon)

### 7.2 Configure LLM 1

| Setting | Value |
|---------|-------|
| **Provider** | `OpenAI-API-Compatible` |
| **LLM server url** | `http://127.0.0.1:11434` |
| **LLM model name** | `hf.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF:Q5_K_M` (or `qwen-small` if you created an alias) |
| **LLM key** | Any dummy value, e.g., `ollama` or `sk-1234` |

**Important**: Do **not** add `/v1` to the URL — NoteLLM appends it automatically because you selected `OpenAI-API-Compatible`.

### 7.3 Configure advanced settings (recommended)

| Setting | Recommended Value |
|---------|-------------------|
| **Advanced Chat Mode** | `ON` (improves context parsing) |
| **llm temperature** | `0.1` (for more deterministic, factual responses) |
| **llm max tokens** | `1024` (reduce to 512 if responses are slow) |

### 7.4 Save and restart

- Save the settings
- **Force-close Joplin** (swipe it away from recent apps) and reopen
- This ensures the plugin loads with the new configuration

---

<a id="note-section-10"></a>

## Step 8: Test the Connection

### 8.1 Create a test note
- Create a new note with some text, e.g., "This is a test note about Android AI."

### 8.2 Select text
- Long-press and drag the handles to select some text

### 8.3 Invoke NoteLLM
- Tap the **NoteLLM icon** (usually a bot or brain symbol in the toolbar)
- If you don't see the icon, look in the three-dot menu

### 8.4 Choose an action
- Select **Summarize**, **Rewrite**, or **Ask a question**
- The AI should process your selection and insert the result directly into your note

---

<a id="note-section-11"></a>

## Step 9: Using NoteLLM Effectively on Mobile

### 9.1 Inline editing (the useful part)

Unlike a separate chat window, NoteLLM on mobile works best when you **select text first**:

| Action | How to trigger |
|--------|----------------|
| **Summarize** | Select text → NoteLLM icon → Summarize |
| **Rewrite / Polish** | Select text → NoteLLM icon → Rewrite |
| **Expand / Continue** | Select text → NoteLLM icon → Continue |
| **Fix grammar** | Select text → NoteLLM icon → Fix grammar |
| **Q&A about selection** | Select text → NoteLLM icon → Ask |

### 9.2 Chat mode (limited utility)

If you tap the NoteLLM icon **without selecting text**, it opens a chat window. On mobile, this is currently limited — the inline editing actions are where the real value lies.

### 9.3 Full-note operations

To work with an entire note:
- Select all text (long-press → Select All)
- Then invoke NoteLLM for summarization or rewriting

---

<a id="note-section-12"></a>

## Troubleshooting

### Issue: "Failed to fetch" or "403" errors

**Cause**: CORS restrictions

**Fix**:
```bash
pkill ollama
export OLLAMA_ORIGINS="*"
ollama serve &
```
Then restart Joplin.

### Issue: "404 page not found"

**Cause**: Wrong API endpoint path

**Fix**: In NoteLLM settings, set the URL to `http://127.0.0.1:11434` (no `/v1` at the end). NoteLLM automatically appends the correct path.

### Issue: Plugin icon does nothing when tapped

**Fix**: Force-close Joplin and restart it.

### Issue: Ollama stops running when Termux closes

**Fix**: 
- Use `termux-wake-lock` to prevent Termux from sleeping
- Or keep Termux running in the background with the Ollama server active

### Issue: Slow responses

**Tips**:
- Reduce `llm max tokens` to 512
- Use a smaller model like `qwen2.5:0.5b` (official Ollama version)
- Close other apps to free up RAM

---

<a id="note-section-13"></a>

## Tips & Best Practices

### Keeping Ollama running

```bash
# Start Ollama with CORS enabled
export OLLAMA_ORIGINS="*"
ollama serve &
```

To keep it running reliably:
- Use `termux-wake-lock` to prevent Android from killing Termux
- Keep Termux in the background (don't swipe it away)

### Performance optimization

The 0.5B model is fast but limited in reasoning. If you need better quality:
- Try `qwen2.5:1.5b` (larger, ~1GB)
- Try `phi3:mini` (3.8B, good balance)
- Try `llama3.2:3b` (3B, well-rounded)

### Storage management

Models are stored in `~/.ollama/models`. To check space:
```bash
df -h ~
```

To remove unused models:
```bash
ollama rm <model-name>
```

### Making CORS permanent

Add to `~/.bashrc`:
```bash
echo 'export OLLAMA_ORIGINS="*"' >> ~/.bashrc
```

### Using the proxy fallback (if CORS still fails)

If `OLLAMA_ORIGINS="*"` doesn't work (some older Ollama versions), use a Node.js CORS proxy:

```bash
npm install express http-proxy-middleware
cat > proxy.js << 'EOF'
const express = require('express');
const { createProxyMiddleware } = require('http-proxy-middleware');
const app = express();
app.use((req, res, next) => {
  res.header('Access-Control-Allow-Origin', '*');
  res.header('Access-Control-Allow-Headers', '*');
  res.header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS, PUT, DELETE');
  if (req.method === 'OPTIONS') return res.sendStatus(200);
  next();
});
app.use('/v1', createProxyMiddleware({ target: 'http://127.0.0.1:11434', changeOrigin: true }));
app.listen(3000, () => console.log('CORS proxy on port 3000'));
EOF
node proxy.js &
```

Then set NoteLLM's URL to `http://127.0.0.1:3000`.

---

<a id="note-section-14"></a>

## Summary

| Component | What it does |
|-----------|--------------|
| **Termux** | Provides a Linux environment on Android |
| **Ollama** | Runs the local LLM server |
| **Qwen2.5-0.5B** | The lightweight AI model (~522MB) |
| **Joplin** | The note-taking app |
| **NoteLLM** | The plugin that connects Joplin to Ollama |

The key to success on mobile is:
1. **CORS configuration** — `export OLLAMA_ORIGINS="*"` before starting Ollama
2. **Correct URL** — `http://127.0.0.1:11434` (no `/v1`)
3. **Select text first** — inline editing is where NoteLLM shines on mobile

---

<a id="note-section-15"></a>

## Final Notes

- **Privacy**: Everything runs locally — no data ever leaves your phone
- **Cost**: Zero — no API fees, no subscription
- **Offline**: Works without internet after the initial model download
- **Limitations**: The 0.5B model is small; it's fast but not as capable as larger models

If you get stuck at any step, check the Termux logs for error messages. The most common issue is CORS, and the fix is always the same: `export OLLAMA_ORIGINS="*"` and restart Ollama.

Enjoy your private, offline AI assistant inside Joplin! 🚀
