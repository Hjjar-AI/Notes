# Legal and selling preparation

A preparation list, not legal advice. The AI can collect facts from the code and tell you which questions to ask. A lawyer in the country where you sell decides whether you comply, and an app store decides whether it publishes you.

Nothing here authorises the claim that an app is "compliant", "certified" or "100% secure". Do not let a review, a checklist or an AI produce such a sentence.

## A worked country example

[Syria: app licensing, personal data and selling](syria-app-licensing-data-and-selling.md) applies this list to one country: the health-app licence and its deadline, the data-protection permit and its 72-hour leak duty, the cybercrime retention requirement, the health-app application form, the online-selling registration, payments licensing, copyright without registration, Telegram's API terms, and why there is no Syrian Google Play account. Copy its shape for your own market: statutes named and dated, each claim marked as primary or secondary source, and an explicit list of what could not be verified.

## How to use it

Give the AI a copy of the repository and, if you have one, the previous version. Ask for facts and questions, not conclusions. Keep its answers, because the second question from a lawyer or a store reviewer is usually "where did this list come from".

## Part 1: facts the AI can collect from the code

- [ ] L1. **Data map.** Every category of personal or sensitive data the app collects or generates: what it is, why it is collected, where it is stored, who can see it, how long it is kept, and how it is deleted.
- [ ] L2. **Recipients.** Every third party that receives data (hosting, backups, mail, analytics, crash reporting, payments, messaging platforms, AI providers), the country each one processes in, and the field list each one receives.
- [ ] L3. **Dependency licences.** The licence of every direct and transitive dependency. Flag GPL, AGPL, LGPL, non-commercial, source-available and unknown licences, and say what each would force you to do.
- [ ] L4. **Third-party assets.** Code, icons, fonts, images, sounds and datasets copied from elsewhere, with the source and the licence for each.
- [ ] L5. **Regulated claims.** Any feature, text or marketing line that suggests a diagnosis, a treatment, a dose, a medical device function, a legal or financial determination — anything that could pull the product into a regulated category in the target market.
- [ ] L6. **AI features.** Where the product sends data to a model, what it sends, whether the provider trains on it, and whether users are told.
- [ ] L7. **Minors.** Whether the product could be used by or about children, and what that would require.
- [ ] L8. **Draft privacy notice.** A draft that describes what the code actually does, marked **DRAFT — for lawyer review**, in the language of the target market.
- [ ] L9. **Data subject paths.** What the product already supports for export, correction, deletion and consent withdrawal, and what is missing.
- [ ] L10. **Retention reality.** What the retention schedule says against what the code actually deletes, including backups, logs and caches.

Instruction to give the AI: *"List facts and questions. Do not state that the app is legally compliant. Mark anything you inferred from code, rather than confirmed, as inferred."*

## Part 2: questions for a lawyer

- [ ] L11. Which data protection, consumer, health-record, financial or sector rules apply to this product in each country I sell in?
- [ ] L12. What consent do users or patients need to give, who must collect it, and how must it be recorded?
- [ ] L13. May data be stored or processed outside the country, and what must the contract say if it is?
- [ ] L14. How long must records be kept, and when must they be destroyed?
- [ ] L15. Who must be told after a data breach, how quickly, and in what form?
- [ ] L16. Do I need to register a business, register a database, notify a regulator, or appoint a representative?
- [ ] L17. What must the customer contract cover: data ownership, who runs the server, who holds backups, who responds to a breach, support scope, liability limits, and what happens at the end of the contract?
- [ ] L18. Are the claims in my marketing and store listing defensible, including any security or accuracy claim?
- [ ] L19. If AI features are involved, what must I disclose, and what may I not do with customer data?
- [ ] L20. Do I need insurance for this product in these markets?

## Part 3: contracts and customer relationship

- [ ] L21. A written contract with each customer, reviewed by a lawyer, covering L17.
- [ ] L22. A data processing agreement where the customer is the controller and I am the processor — or the reverse, stated clearly.
- [ ] L23. A documented handover of responsibilities: the customer's passwords, their backups, their network, their legal duties.
- [ ] L24. A breach communication path, with a named contact and a template message.
- [ ] L25. An exit path: how the customer gets all data out in a usable format, and what is destroyed afterwards, with a written confirmation.

Never promise a customer that an app is "100% secure", "fully compliant" or "guaranteed accurate". State what was tested, when, and by whom.

## Part 4: building on a third-party platform

Written for a messaging-platform integration, where the platform's API terms are as binding as any law.

- [ ] T1. The store description and any in-app introduction clearly say the product uses the platform's API and is unofficial.
- [ ] T2. The platform's name is not used in the app name unless "Unofficial" precedes it, and its logo and marks are not used as your own.
- [ ] T3. Every way the product makes money is listed in the store description.
- [ ] T4. If the product displays platform content that can carry official sponsored messages, those messages appear and are not blocked or hidden.
- [ ] T5. No feature defeats the platform's privacy model: no ghost mode, no hidden online status or read receipts, no saving of self-destructing content.
- [ ] T6. Platform data is not used to train or build models, or for any purpose the platform forbids.
- [ ] T7. If any code came from the platform's official clients, the copyleft obligations are met — in practice that usually means publishing your source under the same licence.
- [ ] T8. Rate limits, automation limits and anti-spam rules are respected, and the product cannot be used to send bulk unsolicited messages.
- [ ] T9. The platform's current terms have been read at the date of release, with the date recorded, because they change.

## Part 5: publishing on an app store

- [ ] G1. My country can hold a developer account and receive payments, and the tax and banking details are complete.
- [ ] G2. A public privacy policy page exists, and the app links to it.
- [ ] G3. The store's data-safety declaration matches what the code really does (L1 and L2 are the source for it).
- [ ] G4. Any required declaration for the app's category — health, finance, education, children — is completed honestly.
- [ ] G5. If users can create accounts, they can request deletion both in the app and on a web page, and the deletion is real (L9).
- [ ] G6. Only the permissions actually used are requested, each with a justification that would survive a reviewer's question.
- [ ] G7. The listing's screenshots, description and claims match the product, including whether it is unofficial and what it costs.
- [ ] G8. Content, age and advertising ratings are accurate.
- [ ] G9. The reviewer path is documented: test credentials, sample data and a short script, so the app is not rejected for being unreviewable.

## Part 6: what to keep, and for how long

- [ ] R1. The fact list from Part 1, with the date and the commit it was produced from.
- [ ] R2. Every licence text and attribution shipped with the product.
- [ ] R3. The signed customer contract and the accepted privacy notice, with version and date.
- [ ] R4. The store listing text and the declarations submitted, per release.
- [ ] R5. The record of any breach, near miss or customer data request, and what was done.

Keep these where a successor could find them. A compliance story that depends on one person's memory is not a compliance story.

## What the AI must not do

- State that the product complies with any law, regulation or platform policy.
- Write a privacy notice and present it as final.
- Advise on a specific case, jurisdiction or defence.
- Reassure a customer about a security incident.
- Produce a "certification" or a badge.

Sources and checks: generalised in January 2027 from a private project checklist written for a health-adjacent app on a messaging platform. The stack and country references were replaced with placeholders, the medical-device item was widened to regulated claims, and coverage was extended with AI features, minors, retention reality, data-subject paths, store declarations and record-keeping. It remains preparation for professional advice, not advice.
