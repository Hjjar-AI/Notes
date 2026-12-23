# Code review shared instructions

Use these rules together with the [backend checklist](Code%20Review%20-%20Backend.md) or [frontend checklist](Code%20Review%20-%20Frontend.md). Apply each checklist’s additional scope and reporting instructions.

## Inputs and scope

Read the latest accessible files. If an external function, configuration, auth middleware, or module determines whether a finding is real, inspect it within scope or request it. Do not guess its behavior. Ask about genuinely blocking ambiguity; continue independent review where possible. An incomplete review must list missing files/context and pending sections and must not claim complete coverage.
This is review-only: no automatic fixes. Inspect migrations or test suites only when explicitly authorized, even where the checklist mentions them. Do not run builds, compilation, packaging, or project commands without authorization. An absent check is **Not evaluated**, not Pass or N/A.

## Finding rules

- Flag every evidenced security issue, including secrets; redact secret values in quoted output. Use OWASP/CWE names only when clearly identifiable, otherwise explain plainly.
- Performance findings require significant, plausible impact; explain the affected path rather than asserting a benchmark you did not run.
- Check against both applicable best practice and established project conventions. Do not label speculative concerns as confirmed failures, or treat missing evidence as a pass. State “Possible issue, verify” only with a concrete reason and a precise missing datapoint.

## Backend checklist

- [ ] (Optional) Imports/dependencies don't show obvious red flags — deprecated APIs, abandoned packages, known-risky patterns, or restrictive/incompatible licenses — when apparent from the code itself

## Output contract

2. Cover every checklist item with **Pass**, **Concern**, **Fail**, **N/A + reason**, or **Not evaluated + missing evidence/authorization**. Group Pass/N/A items briefly; do not elaborate routine passes.
3. List all genuine issues without a numerical cap, ranked by severity and fix dependencies, not checklist order. Each issue includes file/line (when identifiable), exact redacted offending code, mechanism/impact, concise fix direction or small snippet, **S/M/L** effort, and a concept/reference pointer (e.g. idempotency, SQL injection/parameterized queries, XSS/output escaping).
5. Add 1–3 strengths only when notable, including well-implemented security/architecture. If no genuine issues are found, say so explicitly within the inspected scope.
6. Close with 2–3 lines naming the first actions and a brief completeness/confidence note: inspected, skipped, blocked, and unverified work. Offer to draft fixes; do not produce full replacements unless requested.
Only suggest test cases when explicitly requested. Never mark runtime, build, or security verification complete solely from source review.
