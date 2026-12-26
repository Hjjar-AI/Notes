# Kobo XLSForm skills

Two complete skill packages for building KoboToolbox / XLSForm survey forms, filed here from a saved chat draft that previously sat unsorted at the repository root as `kobo drafts`. Everything is project-agnostic: no real names and no country-specific lists — ID and phone patterns are placeholders you adapt.

**Source and limits:** the content was built from training knowledge of the official sources — [xlsform.org](https://xlsform.org), [support.kobotoolbox.org](https://support.kobotoolbox.org), [docs.getodk.org](https://docs.getodk.org) — without live browsing, and features evolve.

**Verify before trusting:** items flagged **(verify)** in the files — range `parameter` keys, `compact-2/3/4`, external CSV upload path, export format list, REST/webhook details — should be checked against [xlsform.org](https://xlsform.org) and [support.kobotoolbox.org](https://support.kobotoolbox.org), since they were compiled from memory rather than live docs.

For an existing form, start with [Revise a form from workbooks, screenshots, and feedback](kobo-xlsform-skill/references/10-revising-existing-forms.md). Use the [iterative artifact review](../iterative-artifact-review.md) for intake and approval tracking that also applies outside Kobo.

## 1. [`kobo-agent/`](kobo-agent/AGENTS.md) — multi-skill agent repo

A master agent ([`AGENTS.md`](kobo-agent/AGENTS.md)) plus nine focused skills. The draft notes to rename `AGENTS.md` to `CLAUDE.md` for Claude Code.

```
kobo-agent/
├── AGENTS.md                      ← master agent (rename to CLAUDE.md for Claude Code)
└── skills/
    ├── 01-xlsform-basics/SKILL.md
    ├── 02-question-types/SKILL.md
    ├── 03-logic-validation/SKILL.md
    ├── 04-lists-cascading/SKILL.md
    ├── 05-appearance-languages/SKILL.md
    ├── 06-repeats-advanced/SKILL.md
    ├── 07-deployment-data/SKILL.md
    ├── 08-quality-review/SKILL.md
    └── 09-example-library/SKILL.md
```

### Install

```bash
# Use the skills with Claude Code / Claude app:
#   copy each skills/<name>/ folder into ~/.claude/skills/
#   (project-level: put the repo in the project and symlink or copy to .claude/skills/)
# Claude Code reads AGENTS.md; for the Claude app rename it to CLAUDE.md.

cd kobo-agent && git init -b main && git add . && git commit -m "KoboToolbox agent skills"
gh auth login
gh repo create kobo-agent --private --source=. --remote=origin --push
```

## 2. [`kobo-xlsform-skill/`](kobo-xlsform-skill/SKILL.md) — single skill package

One entry-point skill ([`SKILL.md`](kobo-xlsform-skill/SKILL.md)) with ten references and four worked examples.

**What's included (project-agnostic, no hospital name):**

```
kobo-xlsform-skill/
├── SKILL.md                          ← max agent entry point
├── references/
│   ├── 01-xlsform-structure.md       ← 3 sheets, columns, types
│   ├── 02-field-types.md             ← every type + when to use
│   ├── 03-constraints.md             ← regex, logic, validation
│   ├── 04-choices-cascading.md       ← choice_filter, cascading selects
│   ├── 05-calculations.md            ← concat, date, number, uuid
│   ├── 06-grouping-repeats.md        ← begin_group, begin_repeat
│   ├── 07-best-practices.md          ← form design rules
│   ├── 08-deployment.md              ← testing, export, offline
│   ├── 09-multi-language.md          ← labels in multiple languages
│   └── 10-revising-existing-forms.md ← source audit, optional history, and export
└── examples/
    ├── example-01-staff-census.md    ← one-time personnel census
    ├── example-02-needs-assessment.md← humanitarian needs
    ├── example-03-disease-surveillance.md ← health reporting
    └── example-04-household-survey.md← household demographics
```

### Publish to a new Git repository

Run these commands **inside the `kobo-xlsform-skill/` folder** after creating all files:

#### Option A: Using GitHub CLI (`gh`)

```bash
git init -b main
git add .
git commit -m "Add Kobo XLSForm builder skill with references and examples"
gh repo create kobo-xlsform-skill --public --source=. --push
```

#### Option B: Without `gh` CLI

```bash
git init -b main
git add .
git commit -m "Add Kobo XLSForm builder skill with references and examples"
git remote add origin https://github.com/YOUR_USERNAME/kobo-xlsform-skill.git
git push -u origin main
```

#### Option C: Create repo first on web

1. Go to **github.com/new**
2. Name it `kobo-xlsform-skill`, make it **Public**, do **not** add README
3. Then run:

```bash
git init -b main
git add .
git commit -m "Add Kobo XLSForm builder skill"
git remote add origin https://github.com/YOUR_USERNAME/kobo-xlsform-skill.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

## Follow-ups noted in the original draft

- A small Python script (`build_xlsx.py`) that turns the TSV blocks into a valid `.xlsx` and runs `pyxform` validation automatically, closing the "untested form" gap.
- Tailor the publish command to a GitHub username, decide public vs private, and optionally add more example forms (monitoring form, training form, asset tracking).

[Agent workflows](../README.md) · [Main index](../../README.md)
