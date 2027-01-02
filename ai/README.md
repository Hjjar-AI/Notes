---
title: AI and Local Models - Index
---

# AI and Local Models

## Cheat sheet

| Need | Use |
| --- | --- |
| Engine | Ollama (daemon, port 11434) · llama.cpp (`llama-server`, Llama Chat UI, default port 9931) · KoboldCpp (CPU/AVX2) |
| Low RAM | Q4_K_M quant · `-c 2048 -t 2` · `OLLAMA_KEEP_ALIVE=30s` (default 5 min) |
| Light UI / light theme | smOllama, Mallama, LLamaStudio, Alpaca (Flathub/GTK), ollux (GitHub) |
| OpenAI-compatible API | `/v1` ignores `num_ctx` — set `OLLAMA_CONTEXT_LENGTH`, bake into a Modelfile, or use native `/api/chat` |
| Access notes | [AI access and optimization](syrian-ai-access-and-optimization-2026.md) · [AI, code generation and certainty](ai-code-generation-and-certainty.md) · [OpenRouter API examples](openrouter-api-examples.md) |

Full recipes: [Lightweight local AI runners](local-models/lightweight-local-ai-runners-on-linux.md) · [Offline LLMs on legacy PCs](local-models/offline-llms-on-legacy-pcs.md)

Model fundamentals, device constraints, and saved API and access references. Treat dated access and model availability as historical.

[Library index](../README.md)

Local models, context preparation, access notes, and saved configuration guides.

## Access, fundamentals and examples

- [Syrian AI Access and Optimization - 2026](syrian-ai-access-and-optimization-2026.md)
- [AI, Code Generation, and Certainty](ai-code-generation-and-certainty.md)
- [OpenRouter API examples](openrouter-api-examples.md)

## Local Models

- [Local models - folder index](local-models/README.md) — engines, hardware constraints and the recipes below
- [Offline LLMs on Legacy PCs](local-models/offline-llms-on-legacy-pcs.md)
- [Lightweight Local AI Runners on Linux](local-models/lightweight-local-ai-runners-on-linux.md)
- [Qwen2.5-3B on Low-Spec Hardware](local-models/qwen2.5-3b-on-low-spec-hardware.md)

## Prompting

- [Prompting - folder index](prompting/README.md) — context preparation and the prompt libraries below
- [Medical study prompting guide (Arabic)](prompting/medical-study-prompting-guide.md)
- [Medical study prompt library (Arabic)](prompting/medical-study-prompt-library.md)
