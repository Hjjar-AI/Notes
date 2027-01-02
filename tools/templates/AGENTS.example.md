# Project agent instructions

## Start here

- Read the current state and handoff (`docs/handoff.md`), open plan (`docs/plan.md`), and verification record (`docs/verification.md`).
- Check the active branch and working tree. Preserve unrelated edits.
- Trace each change through its normal callers and the source that owns the contract.

## Project rules

- Add the repository's actual ownership paths, branch rules, supported platforms, and stable product decisions here.
- Use narrower instructions for subtrees with distinct contracts, such as release signing, content import or generated assets.
- Keep credentials, private records and signing material in the project's protected local storage. Use synthetic fixtures in examples.

## Verification

- List the project's actual source checks and the commands that run them here.
- Document any project-specific approval boundaries for builds, suites, migrations, staging, publishing and devices. Keep them scoped to the activity and environment they govern.
- Record the revision, environment, exact scope and outcome for each performed check. Keep unfinished work in the plan and enduring instructions in their topic guides.
