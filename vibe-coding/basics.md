# Vibe coding: the basics

## Definition

Vibe coding is a term popularized in early 2025, often credited to Andrej Karpathy, for building software by describing what you want in natural language and letting an AI coding assistant generate most or all of the code. You stay focused on the intent (the feature, the behavior, the look) and let the assistant handle implementation details such as syntax, boilerplate, and much of the debugging.

## Key traits

- **Conversational workflow.** You prompt, review the result, then prompt again to refine ("make the button bigger," "handle the error case") rather than editing the code by hand.
- **Low code literacy assumed.** It is often discussed as a way for non-programmers and hobbyists to build working apps, websites, or prototypes.
- **Fast iteration over deep understanding.** The emphasis is on getting something working quickly, sometimes without fully reading the generated code.
- **Associated tools.** Cursor, Replit's AI agent, Claude Code, GitHub Copilot's agent mode, Bolt, v0, and similar AI-first coding environments.

## Praise and criticism

Supporters say it greatly lowers the barrier to building software and speeds up prototyping.

Critics point to three risks:

- Code nobody fully understands can hide bugs or security holes.
- It can produce messy, hard-to-maintain projects as they grow.
- It works better for small scripts and prototypes than for production systems with real reliability and security requirements.

## Where it fits

| Fits well | Needs more care |
| --- | --- |
| Small scripts and personal tools | Anything that handles personal, medical, or financial data |
| Prototypes that test an idea | Apps other people depend on every day |
| Single-user, low-stakes apps | Systems with logins, payments, or data sync |
| Learning by building | Code you will have to maintain for years |

## What makes it work

Good results depend mostly on process rather than prompting skill: keep each change small, verify it, keep a rollback point, and read what changed. The other guides in this folder turn that into checklists.
