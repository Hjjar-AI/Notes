# Notes: technical, study and project guides

<a id="git-github-and-android-distribution"></a>
<a id="toolchains-verification-and-recovery"></a>
<a id="workstation-specific-guides"></a>

| What you want to do | Start here |
| --- | --- |
| Use Git, collaborate on GitHub, recover work or consolidate repositories | [Git and GitHub](git/README.md) |
| Design workflows, audit CI, or install Android workflow templates | [GitHub Actions](git/github-actions/README.md) |
| Share Android toolchains, widen API support, sign an APK or review native UI | [Android development](android/README.md) |
| Learn Kotlin and Android development, or pick a lightweight Linux local-AI runner | [Kotlin Android roadmap](android/kotlin-android-learning-roadmap.md) · [Lightweight AI runners](ai/local-models/lightweight-local-ai-runners-on-linux.md) |
| Consolidate a Compose interface or review an app's hard paths (backups, schema, revocation, offline) | [Android UI consolidation](android/devices-and-ui/android-ui-consolidation-review.md) · [resilience review](android/devices-and-ui/native-app-resilience-review.md) |
| Verify behavior, diagnose incomplete runs or design backup and offline recovery | [Verification and recovery](verification-and-recovery/README.md) |
| Configure VS Code, navigate Git in the editor, or use isolated Codex environments | [IDE and workstation setup](ide/README.md) |
| Host a Python app, rehearse database restore, or package a Windows client | [Deployment and operations](operations/README.md) |
| Write agent instructions, revise an artifact, review a workflow, or leave a handoff | [Agent workflows](agent-workflows/README.md) |
| Audit security, check production readiness, or collect legal facts before selling | [Security and compliance reviews](agent-workflows/prompts/security-and-compliance/README.md) |
| Organize, restructure, source, verify, or deliver a document set | [Agent workflows](agent-workflows/README.md) · [Document research toolkit](agent-workflows/document-research-toolkit.md) |
| Extract and review study materials or practice case presentations | [Clinical study methods](clinical-study/README.md) |
| Choose an AI model, check hardware constraints, or find API examples | [AI and local models](ai/README.md) |
| Design APIs, databases, caching or server-side applications | [Backend development](backend/README.md) |
| Secure applications against the OWASP Top 10 | [OWASP Top 10:2025 guide](backend/security/owasp-top-10-2025-guide.md), [ASVS 5.0.0](backend/security/asvs-5.0.0-guide.md), [API Security Top 10 2023](backend/security/api-security-top-10-2023-guide.md), [LLM Top 10 2026](backend/security/llm-top-10-2026-guide.md), [Agentic Applications Top 10 2026](backend/security/agentic-applications-top-10-2026-guide.md) |
| Compare architecture patterns or find scripting and test references | [Software design](software-design/README.md) |
| Configure routing, home networks, Telegram or WebDAV | [Networking](networking/README.md) |
| Give an internal site a readable name, or run DNS and web hosting for a whole network | [Local DNS and intranet hosting](networking/local-dns-and-intranet-hosting/README.md) |
| Set up Linux, Windows, multiple accounts or Termux | [Systems and administration](systems/README.md) |
| Recover a boot error, a hung update or a stuck process, or tune a low-RAM machine | [Systems and administration](systems/README.md), [processes and signals](systems/linux/process-management-and-signals.md) |
| Look up CPUs, server hardware or SATA storage | [Hardware](hardware/README.md) |
| Find office, calendar, PDF or design review references | [Design and document production](design-and-documents/README.md) |
| Choose Arabic calligraphy styles, fonts or RTL behaviour | [Arabic typography](design-and-documents/arabic-typography/README.md) |
| Build a web front end or copy UI templates | [Frontend](frontend/README.md) |
| Find launchers, converters or note migration instructions | [Tools and scripts](tools/README.md) |
| Learn to code from the beginning: Git, HTTP, SQL, login, Linux, testing, deployment, Android | [Programming foundations: twelve guides](learning/programming-foundations/README.md) |
| Find reading roadmaps and saved study notes | [Learning and research](learning/README.md) |
| Review AI-written code, plan a project before the first prompt, or diagnose a failing test | [Vibe coding](vibe-coding/README.md) |
| Look up commands and syntax quickly | [Cheat sheets and quick references](library/cheat-sheets.md) |
| Find a fix from an error message or symptom | [Symptom index](library/symptom-index.md) |
| Look up a term | [Glossary](library/glossary.md) |
| Learn a subject in order, such as Git to CI or a script to a hosted app | [Learning paths](library/learning-paths.md) |
| Read short Arabic summaries of the cheat sheets | [Arabic quick start](learning/arabic-quick-start.md) |
| Review navigation, unresolved links, and code block syntax across the library | [Library maintenance](tools/maintenance/README.md#review-a-library-reorganization) |
| Copy a service unit, Compose file, Nginx block or workflow | [Templates](tools/templates/README.md) |
| Re-check links and code blocks after editing | [Maintenance tools](tools/maintenance/README.md) |

For a new Android distribution, start with the [signing guide](android/signing-and-release/android-signing-keys-and-github-secrets.md) and [Actions guide](git/github-actions/github-actions-builds-artifacts-and-releases.md). Use the [Android workflow kit](git/github-actions/android-kit/README.md) when you want reusable templates.

Follow the [maintenance instructions](AGENTS.md) when editing the library. The [source and verification record](library/guide-sources-and-checks.md) maps the December reorganization to its sources. Keep exact commands, authorization, policies and run results with the adopting project.

<a id="archive"></a>

## Project and source records

- [Working preferences](agent-workflows/working-preferences.md) and the project requirement notes hold the content carried over from the earlier memory exports.
- [Project references](projects/README.md) holds product material for individual projects; reusable rules are in the topic guides.
- The [source and verification record](library/guide-sources-and-checks.md#archive-integration) covers the technology export and describes the dated Aqaqeer extraction.

## Library map

| Folder | Files |
| --- | --- |
| [`agent-workflows/`](agent-workflows/README.md) | 125 |
| [`ai/`](ai/README.md) | 11 |
| [`android/`](android/README.md) | 29 |
| [`backend/`](backend/README.md) | 42 |
| [`clinical-study/`](clinical-study/README.md) | 8 |
| [`design-and-documents/`](design-and-documents/README.md) | 53 |
| [`frontend/`](frontend/README.md) | 29 |
| [`git/`](git/README.md) | 64 |
| [`hardware/`](hardware/README.md) | 7 |
| [`ide/`](ide/README.md) | 14 |
| [`learning/`](learning/README.md) | 16 |
| [`library/`](library/README.md) | 7 |
| [`networking/`](networking/README.md) | 41 |
| [`operations/`](operations/README.md) | 38 |
| [`projects/`](projects/README.md) | 34 |
| [`software-design/`](software-design/README.md) | 12 |
| [`systems/`](systems/README.md) | 43 |
| [`tools/`](tools/README.md) | 47 |
| [`verification-and-recovery/`](verification-and-recovery/README.md) | 5 |
| [`vibe-coding/`](vibe-coding/README.md) | 6 |
