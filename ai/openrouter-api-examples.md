---
title: OpenRouter API Examples
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# OpenRouter API examples

Run the JavaScript server-side with `OPENROUTER_API_KEY` set through protected configuration. Select an available model for your account.

```javascript
fetch('https://openrouter.ai/api/v1/chat/completions', {
  method: 'POST',
  headers: {
    Authorization: `Bearer ${process.env.OPENROUTER_API_KEY}`,
    'HTTP-Referer': '<YOUR_SITE_URL>',
    'X-Title': '<YOUR_SITE_NAME>',
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    model: 'openai/gpt-4o',
    messages: [
      {
        role: 'user',
        content: 'What is the meaning of life?',
      },
    ],
  }),
});

```

```sh
curl https://openrouter.ai/api/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${OPENROUTER_API_KEY}" \
  -d '{
  "model": "openai/gpt-4o",
  "messages": [
    {
      "role": "user",
      "content": "What is the meaning of life?"
    }
  ]
}'
```

## Unverified concern about a custom SDK wheel

A saved comment questioned an `_OAI.py` file in a custom OpenAI SDK wheel. No repository link, sample or analysis came with it, so the claim cannot be checked. Install SDKs from the official package index.
