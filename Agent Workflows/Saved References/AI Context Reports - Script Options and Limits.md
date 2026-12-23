---
title: AI Context Reports - Script Options and Limits
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# AI Context Reports - Script Options and Limits

Saved reference for an earlier extractor. For narrow source review, use the [current source-packet guide](../source-review-packets.md).

## Contents

- [What is “AI context report”?](#what-is-ai-context-report-1)
- [AI context report vs normal content report](#ai-context-report-vs-normal-content-report)
- [Characters](#characters)
- [Tokens](#tokens)
- [Why does the script ask for both chars and tokens?](#why-does-the-script-ask-for-both-chars-and-tokens)
- [Examples](#examples)
- [Simple rule](#simple-rule)
- [If using a small-context AI](#if-using-a-small-context-ai)
- [If using a medium-context AI](#if-using-a-medium-context-ai)
- [If using a large-context AI](#if-using-a-large-context-ai)
- [Important warning](#important-warning)
- [Step 1: Use option 4 first](#step-1-use-option-4-first)
- [Step 2: Use option 7 if structure matters](#step-2-use-option-7-if-structure-matters)
- [Step 3: Use option 8 for full AI context](#step-3-use-option-8-for-full-ai-context)
- [For AI understanding](#for-ai-understanding)
- [For large projects](#for-large-projects)



<a id="what-is-ai-context-report-1"></a>

## What is an AI context report?

In your script, option:

```text
8) AI context bundle
```

creates a report designed to be given to an AI/LLM so it can understand your project.

It usually contains:

1. Project summary  
   - root folder
   - generation time
   - total file count
   - extension counts

2. Project tree  
   - folder/file structure

3. File contents  
   - actual source/config/text files, sorted by importance

So it is like:

```text
Summary
Project tree
File 1 contents
File 2 contents
File 3 contents
...
```

The purpose is to paste/upload that report to an AI and say:

> “This is my project. Help me fix/improve/understand it.”

---

## AI context report vs normal content report

Your script has two similar ideas:

### Options 1, 2, 3: Content report

These are mainly for reversible backup/reconstruction.

They create safe JSONL/Base64 reports like:

```text
file_begin
chunk
chunk
file_end
```

They can later be reversed using option:

```text
6) Reverse parse
```

So options 1/2/3 are better if you want to reconstruct the project later.

---

### Option 8: AI context report

This is mainly for reading by a human or AI.

It is not really meant for reverse parsing/reconstruction.

It is better when you want to ask:

- “What does this project do?”
- “Find bugs.”
- “Improve this code.”
- “Explain the structure.”
- “Add a new feature.”

So:

| Mode | Best for |
|---|---|
| 1/2/3 | Backup / reconstruction |
| 4 | File list only |
| 5 | Import lines only |
| 7 | Tree only |
| 8 | Giving project context to AI |

---

# What do the character/token limits mean?

When the script asks:

```text
Max characters per part (default 160000):
Max estimated tokens per part (default 40000):
```

it is asking:

> How large should each generated report part be before splitting into the next part?

It does **not** mean:

> “Only scan this many characters from the project.”

It means:

> “Each output file, like part01.txt, part02.txt, etc., should stay below this size.”

If the report becomes too large, the script creates more parts:

```text
ai_context_report_2026-06-16_2030_part01.txt
ai_context_report_2026-06-16_2030_part02.txt
ai_context_report_2026-06-16_2030_part03.txt
```

---

## Characters

Characters are actual text characters.

Example:

```text
Hello
```

has 5 characters.

Your script default is:

```text
160000 characters
```

That means each report part will try to stay under about 160,000 characters.

---

## Tokens

Tokens are what AI models use internally.

A token is not exactly one character. It is roughly:

- part of a word
- a word
- a symbol
- whitespace
- code punctuation

For example:

```text
authentication
```

might be multiple tokens.

Your script uses a simple estimate:

```text
1 token ≈ 4 characters
```

So:

```text
40000 tokens ≈ 160000 characters
```

This is only an estimate. Different AI models tokenize differently.

---

## Why does the script ask for both chars and tokens?

Because some people think in characters, and some people think in AI tokens.

The script uses the stricter limit.

Internally, the effective limit is basically:

```text
effective_limit = min(max_chars, max_tokens * 4)
```

So if you enter:

```text
Max characters: 160000
Max tokens: 40000
```

Then:

```text
40000 tokens * 4 = 160000 characters
```

So both limits are basically the same.

---

## Examples

### Example 1

You enter:

```text
Max characters per part: 160000
Max estimated tokens per part: 40000
```

Effective limit:

```text
160000 characters
```

Each part can be about 160k characters.

---

### Example 2

You enter:

```text
Max characters per part: 160000
Max estimated tokens per part: 20000
```

Token limit becomes:

```text
20000 * 4 = 80000 characters
```

So the script will split earlier.

Each part will be about 80k characters, even though you allowed 160k characters.

---

### Example 3

You enter:

```text
Max characters per part: 50000
Max estimated tokens per part: 40000
```

Character limit is stricter.

Each part will be about 50k characters.

---

## Simple rule

If you are confused, just press Enter and accept the defaults:

```text
Max characters per part: default 160000
Max estimated tokens per part: default 40000
```

That is usually fine.

---

# What values should you use?

It depends on the AI you are using.

## If using a small-context AI

Use smaller parts.

Example:

```text
Max characters: 20000
Max tokens: 5000
```

Good for old/small models with around 8k token context.

---

## If using a medium-context AI

Example:

```text
Max characters: 80000
Max tokens: 20000
```

Good for around 32k token context.

---

## If using a large-context AI

Example:

```text
Max characters: 120000
Max tokens: 30000
```

or default:

```text
Max characters: 160000
Max tokens: 40000
```

Good for modern large-context models.

---

## Important warning

Even if an AI supports 128k or 200k tokens, you should not always fill the whole context.

You need space for:

- your question
- AI response
- follow-up conversation
- uploaded file processing overhead

So for large projects, smaller parts are often easier to use.

---

# Does the limit skip files?

Mostly no.

The char/token limit does not usually skip files. It just splits the report into more parts.

But files can still be skipped if:

- file is larger than 1 MB
- file is binary
- file cannot be decoded
- file is inside an excluded folder
- file is excluded by name pattern
- file is a generated report artifact

Your script has this limit:

```python
MAX_FILE_SIZE_BYTES = 1 * 1024 * 1024
```

That means:

```text
1 MB
```

Files larger than 1 MB are skipped.

---

# What should you use for AI?

If your goal is to ask AI about your project, I recommend this workflow:

## Step 1: Use option 4 first

Choose:

```text
4) File paths only
```

This creates a small report containing only file paths.

Give that to the AI and ask:

> “Based on these files, which files are most important for my problem?”

This is very useful for large projects.

---

## Step 2: Use option 7 if structure matters

Choose:

```text
7) File tree only
```

This gives the AI the project shape.

Good for questions like:

- “Where should I add this feature?”
- “Is my project structure okay?”
- “Why is my app not organized?”

---

## Step 3: Use option 8 for full AI context

Choose:

```text
8) AI context bundle
```

Use this when you want the AI to see actual file contents.

---

# What should you choose for Markdown?

When option 8 asks:

```text
Generate Markdown AI context report? (y/N):
```

If you want a nicer readable file, choose:

```text
y
```

It creates Markdown with sections like:

```markdown
## Summary

## Project Tree

## Files

## `main.py`
```

If you want plain text, choose:

```text
n
```

For AI, both can work.

Markdown is usually more readable for humans.

Plain text is sometimes simpler.

---

# Should you export ZIP?

When it asks:

```text
Export generated artifacts to ZIP? (y/N):
```

Choose:

```text
y
```

if you want one ZIP file containing all generated parts.

This is useful if the report is split into many parts.

Example:

```text
ai_context_report_2026-06-16_2030_part01.txt
ai_context_report_2026-06-16_2030_part02.txt
ai_context_report_2026-06-16_2030_part03.txt
ai_context_report_2026-06-16_2030.zip
```

---

# My recommendation for you

If you are confused, use this:

## For AI understanding

Run the script and choose:

```text
8
```

Then accept defaults:

```text
Max characters per part: press Enter
Max estimated tokens per part: press Enter
Generate Markdown AI context report? y
Export generated artifacts to ZIP? y
```

That is the easiest.

---

## For large projects

If the generated report is too big for the AI, use smaller limits:

```text
Max characters per part: 60000
Max estimated tokens per part: 15000
```

Then upload/paste one part at a time.

---

# Very simple summary

```text
AI context report = a file made to give your project to an AI.

Character limit = maximum characters in each output part.

Token limit = approximate AI-size limit for each output part.

If report is too big, the script splits it into multiple parts.

If unsure, accept defaults.
```

And most importantly:

```text
Option 8 = for AI reading.
Options 1/2/3 = for reversible backup/reconstruction.
```
