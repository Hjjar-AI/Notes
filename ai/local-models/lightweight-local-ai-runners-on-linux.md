---
title: Lightweight Local AI Runners on Linux
created: 2026-12-25
---

# Lightweight Local AI Runners on Linux

How to choose and tune a local AI model runner on Linux when RAM is scarce and the interface must stay simple. Project-neutral: use it to pick a stack, then keep exact model files, ports and commands with the adopting project.

Related: [Offline LLMs on Legacy PCs](offline-llms-on-legacy-pcs.md) (hardware and quantization theory), [Qwen2.5-3B on Low-Spec Hardware](qwen2.5-3b-on-low-spec-hardware.md) (model choice), [Ollama architecture and socket binding](../../systems/termux/ollama-architecture-and-socket-binding.md), [Local AI on Termux](../../systems/termux/local-ai-on-huawei-y7a.md).

## Contents

- [1. The core idea: engine and interface are separate layers](#1-the-core-idea-engine-and-interface-are-separate-layers)
- [2. Engine options](#2-engine-options)
- [3. CPU instruction-set builds (the "old PC" problem)](#3-cpu-instruction-set-builds-the-old-pc-problem)
- [4. Minimal interfaces and themes](#4-minimal-interfaces-and-themes)
- [5. Low-RAM tuning: the memory budget](#5-low-ram-tuning-the-memory-budget)
- [6. Model selection for small machines](#6-model-selection-for-small-machines)
- [7. Decision matrix and recipes](#7-decision-matrix-and-recipes)
- [8. Turning this into a small self-hosted project](#8-turning-this-into-a-small-self-hosted-project)
- [9. Verification checklist](#9-verification-checklist)
- [10. Troubleshooting: common failures](#10-troubleshooting-common-failures)

---

## 1. The core idea: engine and interface are separate layers

Almost every tool in this space is one of three things, or a combination:

| Layer | What it does | Examples |
| --- | --- | --- |
| **Engine** | Loads the model, runs inference, exposes an API (HTTP or socket) | `llama.cpp` (`llama-server`), Ollama, KoboldCpp, llama.cpp forks |
| **Interface** | Chat UI, model manager, settings on top of an engine | KoboldAI Lite, smOllama, Mallama, LM Studio UI, built-in web UIs |
| **All-in-one** | Engine + interface packaged together | KoboldCpp, LM Studio, Jan, GPT4All, Valinor |

The RAM-frugal move is to **keep the interface thin**. A browser tab serving plain HTML/CSS/JS costs a few megabytes; a full Electron workspace can cost hundreds before a single token is generated. The winning pattern on low-RAM Linux is:

> **Lean engine (Ollama or llama.cpp) + minimal web page in the browser + a small quantized model.**

The trade-off is never really "GUI vs no GUI" — it is how much RAM the GUI itself holds and how much control you keep over engine flags.

## 2. Engine options

### Ollama

- Background service, terminal-first, no GUI of its own. Probably the lightest *managed* option: it only runs the model plus a small daemon.
- `ollama run <model>` for chat, `ollama serve` for the HTTP API on `localhost:11434`.
- Handles model download, tagging and Modelfiles (`FROM ./model.gguf`) so you can import any local GGUF.
- Overhead: the daemon itself is modest, but a loaded model stays in RAM for 5 minutes after the last request by default — on a RAM-tight machine, set `OLLAMA_KEEP_ALIVE` shorter (e.g. `30s`) or restart the server so idle models unload.
- Best when you want an API for other apps (open-webui, scripts, IDE plugins) to share.

### llama.cpp (bare engine)

- The underlying engine most other tools wrap. Lowest possible overhead: one binary, no daemon, flags for everything.
- `llama-server -m model.gguf -c 2048 --port 8080` starts an HTTP server with a built-in chat interface (**Llama Chat**, SvelteKit/Svelte 5, embedded in the binary — memory-efficient by design). It is on by default; turn it off with `--no-ui`. The current default port is **9931**; older builds used 8080. The built-in UI has no login system, so it is safe only on localhost — bind it beyond the box only behind a proxy (see §8).
- Full flag control is the point: context size, KV-cache quantization, thread count, mmap, offload layers, batch size (see §5).
- Cost: you manage the process yourself (systemd unit, model path, restarts).

### KoboldCpp

- Single portable executable packaging llama.cpp + KoboldAI Lite web UI. No installation, no dependencies.
- Notable for old machines: it ships multiple CPU builds (see §3) and supports partial GPU offload for older GPUs.
- The **"old PC" build** is the compatibility variant that avoids newer CPU instructions; on hardware where the standard build crashes with `Illegal instruction`, this is often the difference between working and not working at all.
- Best all-in-one choice when a single double-clickable file with a usable UI matters more than fine-grained flags.

### LM Studio / Jan / GPT4All

- Polished desktop GUIs for browsing and chatting with GGUF models. All are Electron-class apps: convenient, but visibly heavier on RAM than Ollama or raw llama.cpp.
- LM Studio: strong model browser, local server mode; heavier background footprint.
- Jan: folder-based sideloading, clean offline workflow (see the [offline legacy PC guide](offline-llms-on-legacy-pcs.md) for step-by-step sideload instructions).
- GPT4All: CPU-first with an explicit CPU-execution toggle; needs roughly 8 GB RAM minimum in practice — borderline on 4–8 GB machines.

### Quick engine comparison

| Engine | Interface included | Relative RAM overhead | Control | Best for |
| --- | --- | --- | --- | --- |
| Ollama | No (API only) | Low | Medium | Shared API, automation, headless servers |
| llama.cpp server | Basic web UI | Lowest | Full | Maximum control, flag tuning |
| KoboldCpp | KoboldAI Lite | Low–medium | High | One-file apps, old CPUs/GPUs |
| LM Studio | Full GUI | Medium–high | Medium | GUI-first browsing and testing |
| Jan | Full GUI | Medium | Medium | Offline sideloading workflows |
| GPT4All | Full GUI | Medium–high | Low | Simplest possible desktop chat |

## 3. CPU instruction-set builds (the "old PC" problem)

Prebuilt binaries are usually compiled for modern CPUs (AVX2/FMA or better). On older CPUs (pre-Haswell Intel, pre-Excavator AMD, many Atoms), the process dies instantly with `Illegal instruction` (SIGILL). This is a build-target issue, not a RAM issue — but it is the first thing that breaks on legacy hardware, and it is why "the old PC version worked" when the standard download did not.

**Identify what your CPU supports:**

```bash
lscpu | grep -o 'avx[^ ]*' | sort -u   # lists avx, avx2, avx512f ... if present
grep -o 'avx2\|avx \|sse4_2' /proc/cpuinfo | sort -u
```

**Match the build to the instruction set:**

| CPU signal | Use |
| --- | --- |
| `avx2` present | Standard build is fine (any runner) |
| Only `avx` (no `avx2`) | "AVX-only" / old-CPU mode — e.g. KoboldCpp `--noavx2` (or an `-oldpc` build for AVX1 + older CUDA), llama.cpp compiled without AVX2 |
| Neither `avx` nor `sse4_2` | Very old; KoboldCpp `--failsafe` (any x86-64 CPU), llama.cpp from source with `-DGGML_NATIVE=OFF`, or the most conservative binary available |

Rules of thumb:

1. **If the standard build crashes on start with SIGILL, go down one build tier** (AVX2 → AVX → baseline). KoboldCpp's x64 builds all include compatibility modes — `--noavx2` for AVX1 CPUs, `--failsafe` for no-AVX CPUs — with `oldpc` builds reserved for AVX1 + older NVIDIA cards (CUDA 11). llama.cpp users rebuild from source with the appropriate `GGML_*` options.
2. **GPU builds are a separate axis.** `nocuda`/CPU-only builds avoid NVIDIA library dependencies entirely; an old GPU with broken drivers is best ignored in favor of pure CPU (see the hardware profile in [Offline LLMs on Legacy PCs](offline-llms-on-legacy-pcs.md) — integrated GPUs without compute runtimes give zero acceleration anyway).
3. **RAM and instructions are independent budgets.** Fixing SIGILL gets the binary running; you still need §5's memory budget to keep it from swapping.

## 4. Minimal interfaces and themes

When the engine is headless, add the thinnest UI that meets your need. All of the following are lightweight by construction (plain web tech or native GTK/KDE, no Electron):

| Interface | Type | Notes |
| --- | --- | --- |
| **Built-in `llama-server` web UI** | Web page from the engine | Zero extra install; SvelteKit front end; works offline once loaded |
| **smOllama** | Plain HTML/CSS/JS page for Ollama | Arguably the smallest Ollama chat UI; no dependencies; loads instantly |
| **Mallama** | Self-hosted web UI for Ollama | Simple, fast; explicitly built for modest hardware |
| **Ollama-TUI** | Terminal UI | No browser at all — minimal RAM when every megabyte counts |
| **KoboldAI Lite** | Bundled with KoboldCpp | Full-featured chat UI inside the single executable |
| **LLamaStudio** | Desktop app for llama.cpp | Memory footprint of a few megabytes; manages the server for you |
| **lmux** | Web UI + model manager for llama.cpp | Auto-detects hardware, creates optimized launch profiles |
| **go-llama** | Self-hosted chat UI | Targets low-end hardware, roughly ~50 MB RAM class |
| **Valinor** | Native GTK4 app | Light, native look — unverified in this guide; listed in the source notes, confirm the release before committing |
| **KAIChat** | Native KDE client | Negligible idle RAM consumption on KDE |
| **LocalLightChat** | Lightweight UI | Very small download, sub-second cold start |
| **Alpaca** (GNOME/Flathub) and **ollux** (GitHub) | Native GTK desktop clients for Ollama | Newest 2026 additions to the list; lightweight native look |

**Light/white theme:** most of these are configurable — KoboldAI Lite has theme settings, browser-based UIs follow simple CSS that is usually light by default or one toggle away, and native GTK/KDE apps follow the system theme (set a light GTK/KDE theme and they inherit it). If a bright interface is a hard requirement, browser UIs and GTK apps satisfy it trivially; check dark-only themes in LLamaStudio-type tools before committing.

**Browser RAM warning:** the UI page is light, but the *browser* is not. On a 4 GB machine, a Chromium session with many tabs can out-consume the model. Use a single dedicated tab, a lightweight browser, or a terminal UI (Ollama-TUI) when RAM is critical.

## 5. Low-RAM tuning: the memory budget

### The math

```
peak RAM ≈ model weights (file size of quantized GGUF)
         + KV cache  (≈ 2 × layers × kv_dim × bytes_per_value × context_tokens)
         + compute buffers / activations
         + engine overhead
         + OS + desktop + browser
```

Model weights dominate; KV cache scales linearly with context length. Everything above the line must fit in *physical* RAM — once the kernel starts swapping model pages, token generation collapses (well under 1 tok/s) or the process is OOM-killed.

**Worked example (8 GB machine, desktop idle ~1.5 GB, browser ~0.5–1 GB):**

- Budget for the engine: ~5 GB
- 3B model at Q4_K_M ≈ 2.0 GB weights
- Leave ~3 GB for KV cache + buffers → context 4096 is comfortable; context 32768 would add gigabytes and must be avoided

### Engine flags and settings that actually save RAM

| Knob | Where | Recommendation for low RAM |
| --- | --- | --- |
| Context size | `-c` / KoboldCpp context setting / Ollama `num_ctx` | Start at **2048–4096**. Double only if you measure the need. |
| KV-cache quantization | llama.cpp `-ctk q8_0 -ctv q8_0` (or `q4_0`) | Compresses the cache with small quality loss — one of the biggest wins at large context. |
| Threads | `-t` | Set to **physical cores**, not hyperthreads; fewer threads = less buffer memory and often steadier speed. |
| mmap | `-m` / default on | Keep enabled: lets the kernel page model weights from disk instead of pinning them all. |
| Model unload | Ollama `OLLAMA_KEEP_ALIVE`, LM Studio/Jan equivalents | Short keep-alive so idle models release RAM. |
| GPU offload | `-ngl` / KoboldCpp GPU layers | **0 for pure CPU.** Partial offload only helps if VRAM is real and drivers are healthy. |
| Batch size | `-b` | Lower (e.g. 128–256) trims compute buffers on tight machines. |
| Swap | OS | A little swap prevents instant OOM, but never *run* on swap — treat swapping as failure. |
| Background apps | OS | Close browsers, Electron apps, indexers. On Windows especially, idle overhead is 3.5–4 GB (see [the OS comparison](offline-llms-on-legacy-pcs.md#2-operating-system-memory-footprints--kernel-efficiency)); a lean Linux desktop returns ~7 GB of runway on an 8 GB box. |

### Operating system choice

Same hardware, different ceiling: a minimal Linux desktop (XFCE/MATE class) idles around 0.7–1.0 GB versus 3.5–4.0 GB on Windows 10 — on an 8 GB machine that is the difference between a 7 GB and a 4 GB model budget. The legacy-PC guide has the full comparison and a safe test method (boot a live USB before committing).

## 6. Model selection for small machines

General rules (details and measurements in [Qwen2.5-3B on Low-Spec Hardware](qwen2.5-3b-on-low-spec-hardware.md)):

1. **1B–3B parameters, Q4_K_M** is the sweet spot for 4–8 GB machines. Q4 keeps ~95% of base quality at ~75% size reduction.
2. **Q5_K_M** when you have headroom — noticeably better instruction-following and less "text stripping," worth it on a lean Linux desktop.
3. **Avoid Q2 for anything but experiments**; degradation (dropped paragraphs, repetition loops) shows up exactly when you least can afford hallucination.
4. **Language matters more than size for Arabic-heavy work**: Qwen 2.5/3 1.5B–3B handle Arabic far better than Llama 3.2 1B or Phi-family models at the same size. See the model matrix in the legacy-PC guide.
5. **Quantization type vs. quantization of context**: weights are fixed once chosen; context is the knob you can turn down per session.

## 7. Decision matrix and recipes

### Decision matrix

| Your situation | Pick |
| --- | --- |
| Lowest RAM, terminal-friendly | llama.cpp server (`-c 2048 -ctk q8_0 -ctv q8_0 -t <cores>`) + built-in web UI, or Ollama + Ollama-TUI |
| Easiest all-in-one, old CPU | **KoboldCpp old PC build** — single file, built-in UI, no install |
| Want an API several apps share | Ollama + one thin web UI (smOllama/Mallama) |
| Native desktop app, light theme | Valinor (GTK) or KAIChat (KDE) |
| Maximum flag control, systemd-managed | llama.cpp `llama-server` as a service + any thin UI |
| GUI-first model browsing, RAM not critical | LM Studio or Jan |

### Recipe A — absolute lightest (≈4 GB RAM machine)

```bash
# engine: llama.cpp llama-server, or Ollama if you want the API
llama-server -m ~/models/qwen2.5-3b-instruct-q4_k_m.gguf \
  -c 2048 -ctk q8_0 -ctv q8_0 -t 2
# open the built-in UI at http://127.0.0.1:9931 (current default port) — no other software needed
```

### Recipe B — one-file app (no terminal after launch)

1. Download the KoboldCpp **old PC / CPU** build for your instruction set (§3).
2. Load a Q4 GGUF (1B–3B), set context 2048–4096 in the launcher.
3. Set threads to physical cores; leave GPU layers at 0 unless a healthy GPU exists.
4. Choose the light theme in the KoboldAI Lite UI settings.

### Recipe C — shared local service (small project shape)

1. Ollama as a systemd service (`ollama serve`) with `OLLAMA_KEEP_ALIVE=5m`.
2. Thin web UI (smOllama or Mallama) pointed at `localhost:11434`.
3. Bind to `127.0.0.1` only; if other machines must reach it, put it behind the reverse-proxy and TLS patterns in [Nginx reverse proxy](../../operations/nginx/nginx-reverse-proxy-practical-guide.md) and never expose the raw API to the internet — local model APIs are unauthenticated by default.
4. Record exact model tags, flags and ports in the adopting project's runbook, not in this guide.

## 8. Turning this into a small self-hosted project

If the goal is more than a one-off chat, treat it as a service:

- **Unit file:** wrap the engine in a systemd unit (pattern: [systemd services and timers](../../systems/linux/systemd-services-and-timers.md)) with `Restart=on-failure`, a dedicated unprivileged user, and `MemoryMax=` so an oversized model request cannot take down the box.
- **Health check:** a timer or script that curls the engine's health endpoint and logs tokens/second for regressions.
- **Model inventory:** a directory convention (`~/models/<family>/<quant>.gguf`) plus a one-line manifest of size, quant and intended language — mirrors the sideloading layout in the offline guide.
- **Security:** localhost binding by default; see [server hardening checklist](../../operations/server-administration/server-hardening-checklist.md) before any LAN exposure; model files and chats may contain sensitive data — keep them out of backups you do not encrypt (see [secrets management](../../operations/server-administration/secrets-management.md)). If the engine is exposed beyond localhost, the [OWASP Top 10:2025 guide](../../backend/security/owasp-top-10-2025-guide.md) is the general control reference.
- **Evidence:** keep first-run and post-change measurements (tok/s, peak RSS via `ps`/`/usr/bin/time -v`) with the project so tuning decisions remain auditable.

## 9. Verification checklist

- [ ] `lscpu` checked; the running binary does not crash with `Illegal instruction`
- [ ] Peak RSS of the engine (`ps -o rss= -p <pid>` or `/usr/bin/time -v`) fits the RAM budget with OS + desktop idle
- [ ] Context set to 2048–4096; KV-cache quantization enabled where the engine supports it
- [ ] Threads = physical cores; GPU layers = 0 unless VRAM is genuinely free
- [ ] Idle model unloads (Ollama keep-alive or equivalent) so RAM returns to baseline
- [ ] UI is a single thin page or terminal; browser tab count kept to one on small machines
- [ ] Engine bound to localhost; any LAN access goes through authenticated HTTPS
- [ ] Exact model file, quant, flags and measured tok/s recorded in the adopting project

## 10. Troubleshooting: common failures

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `Illegal instruction` (SIGILL) at startup | Binary built for AVX2; CPU lacks it | Use the AVX-only / old-PC build tier or a baseline build; check §3 |
| Crash or exit during load | GGUF incompatible with the build or a truncated download | Re-download the model; check the model card's compatibility note; verify file size against the registry |
| Tokens crawl, generation stalls, OS swaps in | Model + KV cache + desktop exceed physical RAM | Lower `-c` (context), quantize the KV cache, close background apps; treat swapping as failure, not a mode |
| Process OOM-killed under load | Peak RSS exceeds budget (desktop + browser + model too big) | Tighten §5; drop context to 2048; fall back to a Q4_K_M 1B–3B model |
| Model loads but answers nothing / errors | Wrong family/quant for the engine, or a stale model path in a wrapper | Check the model card for the minimum build; use the exact filename; restart the wrapper |
| Server starts but browser shows an error | Port already in use, or bound to the wrong interface | Change port (`--port`) / bind to 127.0.0.1; `ss -lntp` to find the squatter |
| Ollama ignores your context-length setting | You are using the OpenAI-compatible `/v1` endpoint, which silently drops `num_ctx` | Set `OLLAMA_CONTEXT_LENGTH` on the server, bake `num_ctx` into a Modelfile, or use the native `/api/chat` endpoint; confirm with the `ollama ps` CONTEXT column |
| Ollama UI loads but says "model not found" | Model tag mismatch | `ollama list` to see the exact tag; use the same string in the UI |
| Ollama keeps the model in RAM after use | Keep-alive too long | `OLLAMA_KEEP_ALIVE=5m` or shorter; restart `ollama serve` after the change |
| Browser eats the RAM the model needs | Chromium with many tabs on a small machine | One dedicated tab, a lightweight browser, or a terminal UI (Ollama-TUI) |
| First request after idle is slow, then fast | Keep-alive dropped the model; reload | Expected; raise keep-alive if latency matters more than RAM |

## References

- llama.cpp project and server documentation — `github.com/ggml-org/llama.cpp`
- Ollama — `ollama.com` (API docs under `github.com/ollama/ollama`)
- KoboldCpp releases (build variants incl. old-PC/CPU builds) — `github.com/LostRuins/koboldcpp`
- Lightweight UIs discussed: smOllama, Mallama and LLamaStudio (GitHub/PyPI), go-llama (GitHub), KAIChat (KDE), LocalLightChat (install-free download), Alpaca (Flathub) and ollux (GitHub). Ollama-TUI (text-mode), lmux and Valinor are listed as named in the source notes and are not independently verified — confirm before committing.
- Model quantization background: the [quantization section of the offline legacy PC guide](offline-llms-on-legacy-pcs.md#3-mathematical-fundamentals-of-quantization-gguf-bit-precision)
