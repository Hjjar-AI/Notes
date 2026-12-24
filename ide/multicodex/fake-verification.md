# Fake setup verification

Date: 11 November 2026.

All 31 checks passed using a temporary fake HOME and a substitute VS Code executable.
No real VS Code launch, extension installation, network login or credential change occurred.

- work: interactive generation succeeds
- work: generation performs no account setup
- work: generated Bash syntax is valid
- work: setup executes successfully in fake HOME
- work: file credential storage configured
- work: credential directory/file permissions are private
- work: application-menu desktop entry validates
- work: account Desktop shortcut matches menu entry and is executable
- work: wrapper selects correct Codex home
- work: inherited routing/database overrides removed
- work: paths with spaces, quotes and shell syntax preserved
- work: project text does not execute shell commands
- work: repeated setup refuses overwrite
- work2: interactive generation succeeds
- work2: generation performs no account setup
- work2: generated Bash syntax is valid
- work2: setup executes successfully in fake HOME
- work2: file credential storage configured
- work2: credential directory/file permissions are private
- work2: application-menu desktop entry validates
- work2: account Desktop shortcut matches menu entry and is executable
- work2: wrapper selects correct Codex home
- work2: inherited routing/database overrides removed
- work2: paths with spaces, quotes and shell syntax preserved
- work2: project text does not execute shell commands
- work2: repeated setup refuses overwrite
- Existing default Codex directory remains unchanged
- Invalid and occupied labels reprompt successfully
- Desktop shortcut can be skipped; optional project can be omitted
- Existing output guide is preserved
- Missing VS Code executable rejected

Real account identities, browser login, desktop launch and persistence after restart remain unverified.
