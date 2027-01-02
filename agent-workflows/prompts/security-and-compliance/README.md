---
title: Security and compliance reviews - Index
---

# Security and compliance reviews

Instructions you give an AI reviewer before it audits an application. Each template is written for the person who owns the product rather than for the person who wrote the code: findings must be proved, explained in plain language, and answered item by item.

[AI prompts index](../README.md)

| Prompt | Use it when |
| --- | --- |
| [Security audit review](security-audit-review.md) | You want an adversarial review of authentication, authorisation, data exposure and mobile or platform clients, with proof for every finding. |
| [Production readiness review](production-readiness-review.md) | The app works and you need to know whether it can be installed, updated, backed up, restored and supported for a paying customer. |
| [Legal and selling preparation](legal-and-selling-preparation.md) | You are preparing to sell or publish, and need the facts a lawyer or an app store will ask for. It is not legal advice. |
| [Syria: app licensing, personal data and selling](syria-app-licensing-data-and-selling.md) | You sell (or plan to sell) in Syria, or you want a worked example of what answering the general checklist actually looks like in one country. |
| [Syria: Decision 24/T app licensing requirements](syria-decision-24-t-app-licensing-requirements.md) | You are building any app that offers medical or health services in Syria and need the actual conditions, annexes and deadlines rather than a summary. |

## How the three fit together

1. **Security audit** first. Nothing else matters if another customer can read this customer's data.
2. **Production readiness** second. A secure app that cannot be restored after a disk failure is not sellable.
3. **Legal and selling** alongside, because the answers it collects (what data you hold, which licences you ship, which platform terms apply) take the longest to obtain.

## Rules shared by all three

- Every checklist item gets one of four answers: **PASS**, **FAIL**, **NOT APPLICABLE**, **NOT CHECKED**. Never blank, never "probably".
- Findings must be **proved** (reproduced on a local copy) or explicitly labelled **seen in code, not reproduced**.
- Work on a copy with synthetic data. Never on live data, live accounts or a production server.
- No code changes before the owner approves the finding list.
- Never print a secret in full, and never put one in a report.
- A fix is not done until a test that failed before it now passes.

## The country layer

The three prompts above are deliberately country-neutral: they tell you which facts to collect and which questions to ask, not what the answer is in any jurisdiction. [The Syrian note](syria-app-licensing-data-and-selling.md) is the worked example — one country, its health-app licence, its data-protection law, its cybercrime retention duty and its store and sanctions situation, with every claim marked as primary text or secondary source. Read it as a model for the country note you need, not as a substitute for one.

## Adapting a prompt

Replace the placeholders in the project brief at the top of each prompt with your stack. Keep the rules section intact: those rules are what stop a review from turning into a list of theoretical risks.

Placeholders in these templates are written as `<like-this>` and are meant to be filled in. They are not shell commands and must not be executed.

Sources and checks: generalised in January 2027 from a set of private project checklists, with the stack-specific examples replaced by placeholders and the coverage extended (tenancy isolation, dependency currency, infrastructure, privacy, release process). Project-specific policy, exact commands and run evidence stay in each adopting repository.
