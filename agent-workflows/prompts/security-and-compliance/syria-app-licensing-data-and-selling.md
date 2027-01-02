# Syria: app licensing, personal data and selling

A worked country example for the [legal and selling preparation](legal-and-selling-preparation.md) checklist. The general checklist tells you which questions to answer; this note shows what the answers looked like for one country in January 2027, with the sources that were reachable and the gaps that were not.

[Security and compliance reviews](README.md)

- [Where to start](#where-to-start)
- [Which laws apply now](#which-laws-apply-now)
- [Personal data protection](#personal-data-protection-law-12-of-2024)
- [Patient data and the clinic app](#patient-data-and-the-clinic-app)
- [Cybercrime and network rules](#cybercrime-and-network-rules-law-20-of-2022)
- [Selling, contracts and consumers](#selling-business-contracts-consumers)
- [Owning the code](#owning-your-code-and-licences)
- [Telegram, Google Play and sanctions](#telegram-google-play-and-sanctions)
- [Questions for a lawyer](#questions-for-a-lawyer-and-what-is-unverified)

> This is research to take to a Syrian lawyer, not legal advice, and it may not cover every rule. Several points rest on news reports, legal-database summaries and search excerpts rather than the official texts — each one says so. Rules in Syria changed repeatedly through 2025 and 2026, so re-check before you rely on a date or a fine.

## Where to start

**Settle the Ministry of Health licence before any clinic uses your app with real patients.** Syria licenses [electronic health apps](https://www.moh.gov.sy/health-app-licensing), and the deadline for apps already running was 2 December 2026.

1. Ask the Ministry's Digital Transformation Directorate whether your clinic app needs the licence.
2. Ask the National Agency for Information Technology Services (NAITS) which app and data permits you need.
3. Decide where the server will be. Hosting outside Syria brings extra rules.
4. Take this note to a lawyer who handles technology and commercial matters.
5. Plan how you will sell without a Syrian Google Play account.

How the rules likely touch each app (a reading to be confirmed, not a ruling):

| Rule | Clinic app | Android app with Django server | Telegram app |
| --- | --- | --- | --- |
| Health app licence | Likely | Only if it offers health services | No, unless it offers health services |
| Personal data permit | Yes, it holds health data | If it processes personal data | If it processes personal data |
| Cybercrime law duties | Possible | Possible | Possible, check carefully |
| Telegram API terms | No | No | Yes |

## Which laws apply now

Laws passed before 2025 generally still apply until replaced, under [Article 51 of the March 2025 Constitutional Declaration](https://magazine.zenith.me/en/politics/constitutional-declaration-and-role-ahmad-al-sharaa). A new People's Assembly first met in July 2026, so expect changes.

| Rule | What it covers | Why you care |
| --- | --- | --- |
| Ministry of Health Decision 24/T (December 2025) | Licensing of health apps | Your clinic app |
| Law 12 of 2024 (قانون حماية البيانات الشخصية) | Electronic personal data | All apps holding user data |
| Law 20 of 2022 (قانون الجرائم الإلكترونية) | Cybercrime and online service providers | Servers and messaging |
| Law 3 of 2014 (قانون المعاملات الإلكترونية) | Electronic transactions | Online contracts and sales |
| Law 7 of 2023 | Created [NAITS](https://naits.gov.sy/laws) | The agency you deal with |
| Legislative Decree 62 of 2013 | Copyright, including software | Owning your code |
| Penal Code, Article 565 | Professional secrecy | Patient information |
| Legislative Decree 12 of 1970, amended | Practice of medical professions | Your clinic customers |

## Personal data protection (Law 12 of 2024)

Health data counts as sensitive, so handling it needs both a permit and the patient's explicit written consent. The law has applied since 1 January 2025. The points below come from a [legal database summary](https://www.bunud.ai/sy/laws/personal-data-protection-law), not the official text.

| Duty | What it asks | Article |
| --- | --- | --- |
| Permit | Whoever controls or processes personal data gets a licence or permit from the Data Protection Authority | 5, 6 |
| Sensitive data | Permit plus explicit written consent. A guardian consents for children | 13 |
| Lawful basis | Explicit consent, unless another legal ground applies | 3, 7 |
| People's rights | See, correct and delete their data, object, withdraw consent, complain | 3 |
| Data leaks | Tell the Authority at once, send details within 72 hours, then tell the person within 3 working days | 8 |
| Data protection officer | Companies appoint one. An individual acts as their own. Both register | 9, 10 |
| Data leaving Syria | Needs adequate protection abroad and a licence, with some exceptions based on explicit consent | 15, 16 |

Penalties include fines and prison. [State media](https://sana.sy/?p=2063936) reported maximums of 12 million pounds and three years. The database summary gives higher figures, so have a lawyer check the text.

Implementing instructions were [issued in 2024](https://moct.gov.sy/news-0194). It could not be confirmed that the Authority is currently accepting permit applications.

For a clinic app, the 72-hour leak duty is a design requirement, not paperwork: you cannot report what you did not log. The [security audit review](security-audit-review.md) covers the logging and access-control questions (A-series and G-series) that make such a report possible.

## Patient data and the clinic app

Apps that provide electronic medical or health services need Ministry approval and NAITS accreditation. The [Ministry page](https://www.moh.gov.sy/health-app-licensing) does not say whether a clinic's internal record system counts, so ask in writing.

- **Rule:** Decision 24/T, [dated 2 December 2025](https://sana.sy/health/2604072/), sets the conditions and technical requirements.
- **Missed deadline:** covered apps that have not applied face suspension.
- **Steps:** apply, complete any missing items, technical review and committee meeting, preliminary approval, then NAITS accreditation.
- **The [application form](https://tawasal.moh.gov.sy/application-license) asks for:** an app description, a privacy policy, the version, platforms, the hosting company and whether hosting is inside Syria.

**Medical secrecy.** Article 565 of the Penal Code [punishes disclosing a professional secret](https://mail.arab-ency.com.sy/details/66) without a lawful reason. Ask whether it reaches you when you maintain a clinic's data.

Build these into the app before you apply:

- [ ] A screen or form that records the patient's written consent
- [ ] A log of who viewed or changed each patient record
- [ ] Export, correction and deletion of a patient's data
- [ ] Logs good enough to report a data leak within 72 hours
- [ ] A privacy policy in Arabic

The first four are ordinary application requirements with a legal deadline attached; the [production readiness review](production-readiness-review.md) covers the backup, restore and data-export parts of the same list.

## Cybercrime and network rules (Law 20 of 2022)

If you count as an online application service provider, you must keep users' data rather than only protect it.

- **What to keep:** [Article 5](https://syria-ex.com/display_art.php?id=27091&catId=0) requires a copy of content exchanged through the app, plus traffic data identifying who posted it. It also requires following national security standards.
- **How long:** the 2022 implementing instructions are [reported to require at least six months](https://windscribe.com/censormap/syria).
- **Penalty for not keeping it:** one to six months in prison and a fine of 2 to 4 million pounds (Article 6).

Ask a lawyer whether your Django server or Telegram app makes you such a provider, and how this fits with Law 12. The two laws pull in opposite directions: one says minimise and delete, the other says retain and hand over.

The law is contested. In July 2026 [Amnesty International](https://www.amnesty.org/en/latest/news/2026/07/syria-suspend-use-of-assad-era-cybercrime-law-pending-reform/) called for its suspension and amendment. Check for changes before you launch.

## Selling: business, contracts, consumers

Selling online is commercial activity, so plan on a [commercial register entry and taxes](https://garslegal.com/ecommerce-store-registration-syria/).

**App permit.** Apps running on Syrian networks have needed a permit after security testing. A [2022 report](https://enabbaladi.net/archives/565501) listed a commercial register copy, identity documents, staff qualifications and a named data protection officer. Ask NAITS what applies today.

**Selling to consumers online.** A [NAITS-hosted regulation](https://naits.gov.sy/storage/media/99811860-538b-48bf-856e-9ebf2edb133a.pdf) (Decision 479, current status unconfirmed) covers:

- Commercial registration of online marketing, plus approvals from the national internet services body and, for electronic payments, the central bank
- Your trade name, register number, address and contacts shown clearly on your site
- Accurate product descriptions, with no false quality certificates
- A proper invoice the buyer can save and print

**Payments.** Payment service providers became a [licensed activity in August 2026](https://aitnews.com/2026/12/22/%D8%A7%D9%84%D9%85%D8%B4%D9%87%D8%AF-%D8%A7%D9%84%D8%AA%D9%82%D9%86%D9%8A-%D9%81%D9%8A-%D8%B3%D9%88%D8%B1%D9%8A%D8%A7-2026/). Collect money through a licensed provider rather than building your own wallet.

Put these in each customer contract (good practice, not a legal list):

- [ ] Who owns the patient data, and who may see it
- [ ] Who runs the server, updates and backups
- [ ] What happens after a data leak, and who reports it
- [ ] Price, support, and limits on your liability
- [ ] How the customer gets their data back when the contract ends

Those five map onto the contract group (part L) of the [general checklists](legal-and-selling-preparation.md#part-3-contracts-and-customer-relationship); the Syrian layer is who signs them and which register number goes on the invoice.

## Owning your code and licences

Syrian copyright law protects software automatically, with no registration required, under [Legislative Decree 62 of 2013](https://www.agip.com/Agip-Country-Service/en/160/C/3).

- **Keep proof of authorship:** your git history and dated releases. That is the practical value of [guide 1 on Git](../../../learning/programming-foundations/01-git.md): signed tags and a clean history are evidence, and a squash-merge habit throws some of it away.
- **AI-written code:** whether you own code an AI wrote was not researched here. Ask the lawyer. The library's [AI code generation notes](../../../ai/ai-code-generation-and-certainty.md) cover the engineering side of the same question: provenance, review and what you can actually defend in a codebase you did not type.
- **Other people's code:** check every library's licence. GPL code can oblige you to publish your own source.
- **Helpers:** if anyone else works on the app, agree in writing who owns the code.

## Telegram, Google Play and sanctions

You cannot currently plan on a Syria-based Google Play account: [Google's supported locations list](https://support.google.com/googleplay/android-developer/answer/9306917) does not include Syria for developers or sellers (copy dated 20 December 2026).

- **Direct installation:** handing customers the app file yourself is the realistic route. Two Google rules apply even then: **developer verification**, whose global rollout began in January 2027 and reaches every installation source, and the **Play policy rules**, which do not apply to an app that is not on Play at all. `adb install` is exempt from verification, but a customer receiving your APK is not — they install through the "advanced flow" unless you registered the package. The [Android basics guide](../../../learning/programming-foundations/12-android-basics.md#15-releasing) sets out the account types, the one-time US$25 fee, the free limited distribution account and the 24-hour wait.
- **No workarounds with false details:** registering with a false country risks losing the account. Ask a lawyer before using a partner abroad.
- **Sanctions:** a [developer's post to Google](https://support.google.com/googleplay/thread/478812390/request-review-of-google-play-access-and-syria-country-support) summarises that the main US and EU restrictions were lifted in 2025 and 2026. Each company still sets its own rules. The library tracks the practical side of that in [Syrian AI access and optimisation](../../../ai/syrian-ai-access-and-optimization-2026.md), which is about which services answer at all rather than which are legal.

**Telegram app.** [Telegram's API terms](https://core.telegram.org/api/terms) apply wherever you are:

- [ ] Say clearly that the app uses the Telegram API
- [ ] Keep "Telegram" out of the name unless "Unofficial" comes before it, and do not use the official logo
- [ ] List every way the app makes money in store descriptions
- [ ] Show official sponsored messages if the app shows channels
- [ ] No ghost mode or other tricks that change Telegram's basic behaviour
- [ ] Do not use Telegram data to train AI

If you break the terms and do not fix it within 10 days of notice, Telegram may cut your API access.

## Questions for a lawyer and what is unverified

Ask these first:

- [ ] Does my clinic app need the Decision 24/T licence, even if it only runs on the clinic's network?
- [ ] Is the Data Protection Authority issuing permits, and what do I do if it is not?
- [ ] Do I or the clinic need the permit, or both?
- [ ] May the server or backups be outside Syria?
- [ ] Do Law 20's data retention duties apply to my apps?
- [ ] How long must patient records be kept?
- [ ] Which business form, permits and taxes do I need to sell software?
- [ ] Is my app a medical device under any rule?

What could not be checked:

- The official text of Law 12 did not load, so its article details come from a summary.
- The text of Decision 24/T and the implementing instructions of Law 12 were not read.
- No record retention period was found, and tax rates and medical device rules were not researched.
- Several points rest on search excerpts or news reports rather than the official texts.
- Fines in Syrian pounds may predate the currency change. Ask what they equal today.

What this note adds after re-checking in January 2027:

- The Google Play developer-verification rules are no longer an open question: the [Android basics guide](../../../learning/programming-foundations/12-android-basics.md#15-releasing) covers registration, the free limited distribution account, the US$25 full account and the `adb` exemption.
- Telegram's API terms were re-read and the six duties above match the current text.
- Nothing else was re-verified: the Syrian legal citations still rest on the sources listed against each claim.

For the durable, country-independent version of this work — the questions, the records to keep, the store declarations and the "what the AI must not do" rules — use [legal and selling preparation](legal-and-selling-preparation.md).

Sources and checks: written from web research in December 2026 and re-checked on 1 January 2027, at the level of secondary sources. The primary texts — Law 12 of 2024, Decision 24/T, the Law 20 implementing instructions and Decision 479 — were not obtained or read, and no lawyer reviewed this note. Google's developer-verification and target-API pages and Telegram's API terms were read in January 2027. Treat every date, fine and article number as needing confirmation, and replace this note rather than extending it when the rules change.
