---
title: Vitest - Feature Comparison
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Advanced Feature Comparison

## Advanced Feature Comparison
While the basic definitions are straightforward, choosing between these modes in a large-scale project involves trade-offs in memory overhead, cache utilization, TTY interactivity, and execution context.

| Advanced Metric      | vitest run                                    | vitest watch                                                   | vitest --ui                                            | vitest coverage                                               |
| -------------------- | --------------------------------------------- | -------------------------------------------------------------- | ------------------------------------------------------ | ------------------------------------------------------------- |
| Execution Lifetime   | Ephemeral (Short-lived)                       | Persistent (Long-lived)                                        | Persistent (Long-lived)                                | Ephemeral or Persistent                                       |
| Memory Footprint     | Low (Frees memory on exit)                    | Moderate (Keeps module graph in memory)                        | High (Requires memory for Vitest + a local web server) | Highest (Heavy overhead due to AST instrumentation)           |
| Cache Behavior       | Reads/writes build cache; starts fresh runner | Heavily relies on incremental compilation and HMR              | Uses HMR + updates a WebSocket state to the browser    | Disables/bypasses certain caches to ensure full code tracking |
| Process Exit Codes   | 0 (Success) or 1 (Failure)                    | Never exits naturally (requires Ctrl+C)                        | Never exits naturally (requires Ctrl+C)                | Matches the companion mode (run or watch)                     |
| TTY / Keyboard Input | None                                          | Interactive prompts (press u to update snapshots, p to filter) | Interactivity is offloaded to the browser UI           | Dependent on whether it is paired with run or watch           |

------------------------------
## The Advanced Architect's Decision Guide## 1. Use vitest watch when...

* You are practicing strict TDD: You want a sub-100ms feedback loop. Because watch mode holds the Vite module graph in memory, it doesn't need to re-parse un-changed files.
* You are actively fixing a broken test: You can press f during watch mode to instruct Vitest to only rerun failed tests, ignoring the passing ones entirely until you are ready.
* You need to frequently update snapshots: Instead of re-running the entire suite, you can run a targeted watch session and press u in the terminal to seamlessly rewrite your inline or file snapshots.

## 2. Use vitest --ui when...

* You are refactoring architectural boundaries: The UI mode includes a Module Graph viewer. If you change a utility function and want to visually see exactly how its dependencies cascade across dozens of component test files, the UI graph makes this instantly clear.
* You are dealing with massive, multi-page Snapshot Diffs: Reading a 500-line git-style diff in a small terminal window is agonizing. The --ui client gives you a side-by-side, syntax-highlighted visual diff tool.
* You are mentoring junior developers or QA engineers: The visual dashboard lowers the barrier to entry, allowing team members to run, filter, and inspect specific tests without knowing terminal flags.

## 3. Use vitest run when...

* You are configuring Git Hooks (Husky/Lint-Staged): Running watch in a pre-commit hook will hang your terminal and block the git commit entirely. run guarantees a clean pass/fail signal.
* Your local machine is low on RAM: Persistent watch servers constantly monitor file systems (using chokidar). On older machines or massive monorepos, keeping this file watcher alive alongside your main application dev server can cause memory leaks or lag. run completely clears out memory when finished.
* You are executing sequential build scripts: For example, vitest run && npm run build. You only want the build step to trigger if the tests are 100% stable right now.

## 4. Use vitest coverage when...

* You are enforcing Quality Gates: Combine it with configuration limits in your vitest.config.ts to fail a build if coverage drops. For example, setting coverage: { thresholds: { lines: 80 } }.
* You are auditing dead code: Running coverage via the V8 provider can help you find entire source files or complex switch/case statements that are never actually called by any business logic.

------------------------------
## Real-World Script Optimization (package.json)
To prevent team members from misusing these modes, an enterprise-grade package.json usually splits these commands explicitly. Here is the recommended setup:

{
  "scripts": {
    "test": "vitest watch",
    "test:fast": "vitest watch --changed",
    "test:ui": "vitest --ui",
    "test:ci": "vitest run",
    "test:coverage": "vitest run --coverage",
    "test:preview-cov": "vitest --ui --coverage"
  }
}


* test:fast utilizes the --changed flag, meaning when you start the watcher, it won't even run the full suite once—it only boots up for files modified in your current git staging area.
* test:preview-cov maps the real-time coverage reports straight into your browser UI, so you can see your test files on the left and a live-updating heatmap of covered code lines on the right.

Are you dealing with a monorepo architecture (like Turborepo or Nx), or are your tests running inside a Docker container? (This changes how file watching and network ports for the UI should be configured).
