# Commit messages and pull requests

- [Write a useful commit message](#write-a-useful-commit-message)
- [Make commits that can be reviewed](#make-commits-that-can-be-reviewed)
- [Open a pull request](#open-a-pull-request)
- [Review a pull request](#review-a-pull-request)
- [Choose a merge method](#choose-a-merge-method)

## Write a useful commit message

A message answers two questions: what changed, and why. The diff already shows how.

```text
Add retry with backoff to the sync client

The sync client failed whole batches on a single timeout. Retry up to
three times with exponential delay so a transient network error no
longer needs a manual re-run.

Refs #142
```

| Rule | Reason |
| --- | --- |
| Subject line of about 50 characters, no trailing period | Fits in one-line log views |
| Imperative mood: "Add", "Fix", "Remove" | Reads as what the commit does when applied |
| Blank line, then a body wrapped near 72 characters | Tools treat the first line as the title |
| Explain motivation and trade-offs in the body | Future maintainers cannot ask you |
| Reference an issue on its own line | Links history to discussion |

Optional convention: **Conventional Commits** prefix the subject with a type such as `feat:`, `fix:`, `docs:`, `refactor:`, `test:` or `chore:`, optionally with a scope (`fix(api): ...`). Use it only if your tools, such as a changelog generator, depend on it. Consistency across a repository matters more than the exact style.

Do not include secrets, private patient or customer data, or credentials in a message. Commit messages are permanent in history.

## Make commits that can be reviewed

- One logical change per commit. A reviewer should be able to say what it does in one sentence.
- Keep refactors separate from behavior changes.
- The repository should build and its tests should pass at each commit, which keeps `git bisect` useful.
- Stage selectively with `git add -p` rather than committing unrelated edits together.
- Tidy work-in-progress commits before review with `git rebase -i` on your own unpublished branch.

## Open a pull request

A small pull request gets faster, better review. If a change needs more than a few hundred lines, split it.

A good description states:

1. **What** changed and **why**.
2. **How it was verified**: commands run and what you observed, or why a test was not possible.
3. **Risks and rollback**: migrations, config changes, feature flags.
4. **Screenshots** for visible changes.

A template at `.github/pull_request_template.md` prompts for this on every pull request:

```markdown
## Summary

<!-- What changed and why -->

## Verification

<!-- Commands run and results, or what could not be run -->

## Risk and rollback

<!-- Migrations, configuration, how to undo -->

## Checklist

- [ ] Tests added or updated
- [ ] Documentation updated
- [ ] No secrets or private data in the diff
```

Use a **draft pull request** to share work early without requesting review. With the GitHub CLI:

```bash
gh pr create --draft --title "Add retry with backoff" --body-file pr.md
gh pr view --web
gh pr checks
```

## Review a pull request

Read the description first, then the diff, then run it if behavior is non-trivial.

| Check | Questions |
| --- | --- |
| Correctness | Does it do what the description says? What are the edge cases and failure paths? |
| Tests | Do they fail without the change? Do they check behavior rather than implementation details? |
| Security | Input validation, authorization, secrets, logging of sensitive data |
| Compatibility | Database migrations, API consumers, older clients, configuration defaults |
| Operations | Logging, timeouts, retries, resource use, rollback |
| Readability | Names, comments that explain why, dead code |

Review habits:

- Separate blocking issues from optional suggestions. Prefix optional ones with "nit:".
- Ask questions instead of assuming a mistake.
- Approve only what you read. Say so when you reviewed part of a change.
- Check the required status checks and that the checked commit is the one you reviewed. See [GitHub repository controls and CI provenance](github-repository-and-ci.md).

## Choose a merge method

| Method | History result | Good for |
| --- | --- | --- |
| Merge commit | Keeps every commit and adds a merge commit | Long-lived branches whose commit history is meaningful |
| Squash and merge | One commit on the target branch | Many small or noisy commits in a feature branch |
| Rebase and merge | Linear history, individual commits replayed | Clean, well-structured commits |

Squash loses individual commit boundaries, so write the final squash message deliberately. Delete merged branches afterward (`git branch -d`, `git fetch --prune`).

Related: [Branches and conflicts](branches-and-conflicts.md), [Coordinate changes across repositories](coordinating-multiple-repositories.md), [Git cheat sheet](git-cheat-sheet.md). [Git index](README.md)
