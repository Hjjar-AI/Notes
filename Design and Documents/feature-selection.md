# Prepare a feature selection review

## Define the selection before proposing features

State the intended audience, product stage, constraints and who will decide. Inventory what already works, what is missing, and what needs a prerequisite. Use a working screen or source reference when available. A feature that extends an existing path often has a narrower rollout than a new workflow.

Give each question or option a short name, a concrete scenario, an observable outcome, dependencies and a cost or effort note where that distinction matters. Group choices by user task. Ask stakeholders to distinguish essential, useful later and out of scope. A question should help decide one thing at a time. Explain how a selection will be used in the next review.

| Example item | What a reviewer needs to know |
| --- | --- |
| Export the current report | The user can open the exported artifact offline. Requires the existing data contract and document layout. |
| Compare report versions | The user can inspect two saved exports. Depends on how versions are identified and retained. |
| Share through a live service | Adds external delivery, credential setup and a separate verification requirement. |

## Explain what is included

On a repository review, start with reachable routes and the data they read or write. Check role definitions, feature flags, settings and the screens that expose them. Treat a name in a changelog as a lead. Verify implementation before presenting an item as available. Keep unverified features and missing gates in the owner’s review notes.

Identify the product’s base workflow, including its required login, roles, records, and audit trail where applicable. Keep these defaults separate from optional modules. Group small controls under the user outcome they support. For each optional item, show dependencies supported by relationships, endpoint requirements or status gates. Explain the meaningful implementation, training or maintenance cost. An interactive checklist can automatically select a prerequisite. If disabling a module is a product requirement, review both the UI and API access boundaries before promising it can be turned off.

Use the [bilingual introduction template](Feature%20Selection%20Introduction.md) when sharing a customer-facing checklist. For initial scoping, a plain-language checklist with one line and an optional short gloss per choice is enough. Add a printable form, dependency map, or priced bundles when they help the decision. Put partial opt-out support and notable gaps such as missing two-factor authentication in the owner’s review.

## Collect selections without a server

An optional self-contained HTML checklist can generate a printable A5 card summary. Use real form inputs, preserve the order and labels of selected items, and include an offline means to print or save. Check an empty selection, a typical selection and the longest practical selection. Match the Arabic layout to the actual export, including mixed-language labels. [Offline HTML and Arabic PDF guide](arabic-and-offline-pdf.md)

## Produce a useful decision record

Include a short introduction and a concise checklist. Provide room for alternatives and dependencies. Present item labels and expected behavior in the audience's language. For Arabic deliverables, validate real RTL layout and confirm the document can be printed. Keep the accepted choice and its rationale with the adopting project.

Sources include the [bilingual introduction template](Feature%20Selection%20Introduction.md), [Clinic UI ownership notes](../../IT%20Projects/Clinic/frontend/docs/ui.md), and the [November memory notes](../AI/Memory%20Notes/README.md#design-and-documents).

<a id="source-shared-project-planning"></a>

<a id="source-shared-project-planning--shared-project-planning"></a>

## Shared Project Planning

- [ ] Features logical Structuring (AI can help you through QAs)

<a id="source-shared-project-planning--turn-an-idea-into-a-project-item"></a>

### Turn an idea into a project item

For each feature, capture **user/problem → expected behavior → inputs/outputs → affected screens/data → dependencies → acceptance evidence → priority/status**. Separate existing behavior, proposed additions, and unanswered questions. Use one focused clarification at a time when an answer changes the design; retain all distinct source requirements.

Project-specific backlogs live under Quiz and Vue Clinic. This is a planning template, not evidence that any feature is implemented. Keep completed work and verification limits in a log; keep remaining work in the plan.

<!-- Original source metadata
---
title: Shared Project Planning
updated: 2026-10-11 15:45:54Z
created: 2026-10-11 15:45:54Z
---
-->

<!-- Integrated feature-selection skill metadata
name: feature-selection-checklist
description: Turn any software project into a customer-facing feature checklist so clients pick only the features they need, which keeps maintenance, testing and onboarding manageable. Use whenever the user wants to scope a product by feature, let customers or clients choose modules, build a feature menu, price or package features, trim an overgrown app, or list "all features" of a codebase, even if they never say "checklist". Works from uploaded repos (zip), a repo path, or a description, in any language (Arabic/RTL included).
-->
