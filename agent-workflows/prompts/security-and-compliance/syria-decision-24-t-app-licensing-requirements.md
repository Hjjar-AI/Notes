# Syria: Decision 24/T on electronic health app licensing

What the Ministry of Health's regulatory decision actually requires, article by article, plus both annexes. This is the primary text behind [the Syrian country note](syria-app-licensing-data-and-selling.md), which until now had to rely on summaries because the decision itself was not available.

[Security and compliance reviews](README.md)

- [Document and status](#document-and-status)
- [Article 1: definitions](#article-1-definitions)
- [Article 2: three classes](#article-2-three-classes-of-app)
- [Article 3: conditions](#article-3-conditions-for-initial-approval)
- [Article 4: the procedure and its deadlines](#article-4-how-the-application-proceeds)
- [Article 5: losing the approval](#article-5-cancelling-an-approval)
- [Article 6: general provisions](#article-6-general-provisions)
- [Article 7: repeal and entry into force](#article-7-repeal-and-entry-into-force)
- [Annex 1: the application form](#annex-1-the-application-form)
- [Annex 2: required documents](#annex-2-required-documents)
- [What this means in practice](#what-this-means-in-practice)

## Document and status

| Item | Detail |
| --- | --- |
| Issuer | Ministry of Health, Syrian Arab Republic |
| Number | Regulatory Decision 24/T — قرار تنظيمي / ٢٤ ت |
| Legal basis cited | Legislative Decree 111 of 1966 (Ministry of Health), Legislative Decree 12 of 1970 (medical professions), Law 50 of 2004 (basic labour law), Law 7 of 2023 (creating NAITS), Regulatory Decision 4 of 2025 (controls for electronic applications operating on the network), and the committee formed by Decision 3267 of 18 August 2025 |
| Signed | Damascus, 18 August 2025 (1447 H) — the signed copy carries a single Arabic date; a SANA report dates the announcement to 2 December 2025, which is a publication date, not the signature |
| Signed by | Minister of Health, Dr Mustafa Nazal Al-Ali |
| Replaces | Regulatory Decision 13/T of 2023, repealed by Article 7 |
| Entry into force | On publication in the Official Gazette |
| Annexes | Annex 1 (application form), Annex 2 (required documents), Annex 3 (class definitions — **not supplied**, only referenced) |

The decision governs **electronic health applications**: apps that use mobile or web technology to provide medical or health services to beneficiaries. It does not say whether a hospital's internal record system, used only by its own staff, counts — that question is still open and is worth asking in writing.

## Article 1: definitions

| Arabic | English | What it fixes |
| --- | --- | --- |
| الوزارة / الوزير | Ministry / Minister | Ministry of Health |
| الهيئة | The Agency | National Agency for Information Technology Services (NAITS) |
| المديرية | The Directorate | Directorate of Informatics inside the Ministry |
| تطبيق الصحة الإلكتروني | Electronic health application | A mobile or web app providing medical or health services to beneficiaries |
| مالك التطبيق | App owner | The natural person who owns the app or is deemed to provide the service through it |
| المستخدم | User | Whoever uses the app to obtain its services |
| المسؤول العلمي | Scientific officer | A person appointed by the owner to supervise the app's scientific and medical content, responsible for the accuracy of the information and services |
| مسؤول حماية البيانات | Data protection officer | A person appointed by the owner, responsible for all technical and administrative procedures that protect data confidentiality and privacy |
| الموافقة المبدئية | Initial approval | An official letter from the Ministry to the Agency granting the owner the right to provide the service through the app **for two years**, once the conditions are met |
| الاعتمادية | Accreditation | A certificate granted by NAITS that lets the app operate on the Syrian network |
| لجنة دراسة الطلبات | Application review committee | Technical committee that studies applications, formed or dissolved by a decision of the Minister |

Two of those definitions carry the practical weight. The **scientific officer** and the **data protection officer** are named individuals with stated qualifications, not roles on an org chart, and both are personally accountable in Article 6. The **two-year approval** is the clock the whole release process runs on.

## Article 2: three classes of app

Apps are classified under Annex 3 into one of three classes:

| Class | Definition | Consequence |
| --- | --- | --- |
| First | Services that **overlap with the professional work** of a physician, pharmacist or medical engineer | Goes to the application review committee (Article 4.4a) |
| Second | Services that do **not** overlap with that professional work | Handled by the Informatics Directorate, which verifies compliance and grants approval in coordination with technical directorates (Article 4.4b) |
| Third | Apps that **contradict laws and regulations** | Application cancelled and the applicant notified (Article 4.4c) |

Which class a clinic app falls into decides the whole timeline: the committee route is the slow one. Because Annex 3 was not supplied, the classification criteria themselves are unverified here.

## Article 3: conditions for initial approval

### Administrative (الشروط الإدارية)

1. The owner must be a legal person — a company or a public body — or a natural person holding a **commercial register**, or the equivalent (syndicates, associations, chambers of commerce and industry).
2. All supporting documents in Annex 2 must be complete.

### General (الشروط العامة)

1. Every contracted or volunteering health professional in the app must be **registered with the Ministry and hold a permanent practising licence** (Syrians), or a temporary licence for foreign practitioners.
2. A **scientific officer** must be appointed, qualified in the relevant field (physician, pharmacist, medical engineer, and so on).
3. A **data protection officer** must be appointed, qualified in information technology, information security or data management.
4. The licence number and date of each contracted professional must be documented and **displayed in the app's database**.
5. Every medicine, device and medical product offered must itself be **registered with the Ministry**.
6. The licence number and date of each device and supply item must be **documented and shown** in the app.
7. Every health facility included — hospital, centre, laboratory, pharmacy, clinic — must be licensed to operate.
8. Services must not conflict with the law; if an objection is raised, the owner must amend or stop the app within a stated deadline.
9. The app must use **international standards for medical terminology and data exchange**, consistent with Syrian law.
10. All information, advice and medical consultations must be documented to scientific documentation standards.
11. The app must not present professionals whose specialisations are not covered by their licences.
12. **No before-and-after photographs and no patient testimonials** used as advertising.
13. **No artificial intelligence as a source of confidential information without review by the treating medical team.**

### Technical (الشروط والمتطلبات الفنية)

1. **Hosting must be on servers inside Syria** for patient and health data. This is the answer to the question the country note left open: for a licensed health app, the data-residency choice is made for you.
2. Open-source software is allowed, but **substantial modifications require prior approval** from the Ministry, and the Ministry must be told of the modifications and their nature before they take effect or are accredited.
3. If the app lets a user create an account, identity must be verified by a **code sent to the user's phone**, and the owner is responsible for the accuracy of user data.
4. If professional accounts (doctor, pharmacist, …) are created for them rather than by them, the app must still verify identity through the phone number, and the owner remains responsible for the accuracy of that data.

Conditions 12 and 13 are the two that surprise people: a clinic app cannot use patient before-and-after photos as marketing, and an AI feature cannot be the source of clinical information unless a treating clinician reviews it. Both are design constraints, not paperwork.

## Article 4: how the application proceeds

1. Apply through the electronic link in Annex 1 — `https://tawasal.moh.gov.sy/application-license` — which must be submitted **both electronically and on paper**, and is registered in the Ministry's diwan **within 15 days**.
2. Attach every document in Annex 2, electronically or on paper.
3. The application goes to the Informatics Directorate, which studies it and checks the conditions. If documents are missing, it contacts the applicant **within 30 days** to complete them; if they are not completed within that period, the application is considered void.
4. Depending on the class: committee review (first), Directorate verification (second), cancellation (third).
5. If a first- or second-class app does not meet all conditions, the applicant is contacted to complete them **within 30 days**; no response within 30 days of notification voids the application.
6. The Ministry then writes to **NAITS** to complete the procedures for the app to operate on the Syrian network and grant **accreditation**.

Read the three deadlines together and the lesson is unglamorous: the application fails on missing paper, not on bad software. The 15-day registration, the 30-day completeness window and the 30-day response window are all administrative, and all of them can expire while you wait for someone to sign a document.

## Article 5: cancelling an approval

The Ministry may cancel an approval previously granted if the app:

1. Breaches the technical requirements for its specialisation, breaches any condition of this decision, or commits any violation of the laws in force — the owner is first notified and given a deadline; if the deadline passes without a fix, approval is cancelled.
2. Stops providing services through the app **without prior notice to the Ministry and without a legitimate excuse**.
3. Is the subject of a **final judicial decision**.

NAITS is informed of the cancellation so it can complete the procedures. An owner whose approval was cancelled **may not reapply until the reason for cancellation is removed**.

## Article 6: general provisions

1. Comply with all laws, regulations and circulars issued by the Ministry and the relevant syndicates.
2. Comply with Ministry directives on medical and health matters.
3. **Do not modify or update the accredited version without Ministry approval**, and inform the Ministry officially of the modifications.
4. The **scientific officer** bears legal and ethical responsibility for any incorrect, misleading or law-breaking medical content in the app, within the duties set out here.
5. The **owner and the data protection officer** bear full legal responsibility for keeping user data confidential and private, and for not disclosing, amending, copying or processing it — or using it for purposes other than the service, or sharing it with a third party without the owner's consent — except as this decision allows.
6. Information exchanged through the app is subject to **medical-file confidentiality**, in line with the law on medical practice and syndicate regulations.
7. The Ministry (Informatics Directorate) **may obtain a copy of the app's database** if it wishes.
8. The Ministry **may monitor, inspect and verify** the integrity of the health services and documents offered through the app, with the health facilities and staff concerned.
9. The Ministry may add special conditions according to the type of service.
10. Professionals must declare any licence the Ministry did not itself grant.
11. The penalties in the laws in force apply to violations by health professionals.
12. The owning company **may not claim compensation** if the app is stopped for breaching this decision or future requirements.
13. The Ministry may lift a stop once the reasons end, and informs NAITS officially so it can complete the procedures.
14. **Renewal of accreditation requires a new approval** from the Ministry and the Agency; the renewal request is submitted **at least 30 days before expiry**.
15. The Ministry may amend this decision; amendments take effect from publication.

Provisions 7 and 8 are the two to read twice before signing: the regulator can ask for a copy of the database and can inspect the service in place. An architecture that could not produce a defensible export on request is not ready for this regime.

## Article 7: repeal and entry into force

1. Regulatory Decision 13/T of 2023 is repealed.
2. This decision is published in the Official Gazette and takes effect from its publication.

## Annex 1: the application form

A single-page form. Every field is marked mandatory (ملاحظة: كافة الحقول إلزامية ويجب إدخالها).

| Field (Arabic) | Field (English) |
| --- | --- |
| اسم التطبيق (باللغة العربية) | Application name, in Arabic |
| Application Name — For English | Application name, in English |
| الخدمات المقدمة من خلاله | The service offered through the app |
| رقم نسخة التطبيق | App version |
| نظام التشغيل | Platform: Web ☐ Android ☐ iOS ☐ |
| اسم الجهة المطورة | Developer name |
| استضافة التطبيق | Hosting: inside Syria ☐ outside Syria ☐ |
| اسم الجهة المستضيفة | Hosting company |
| اسم الجهة مالكة التطبيق | Owner |
| البريد الإلكتروني | Email |
| المحافظة | Governorate |
| الهاتف | Phone |
| العنوان | Address |

Three declarations are signed with the form: that the applicant has read and will comply with the regulatory decisions on electronic applications and the regulations of the Ministry and the relevant syndicates (physicians, dentists, pharmacists, medical professions); that other necessary approvals will be completed; and that the applicant will respond to amendments to the job requirements according to the type of service during the trial period. The form is signed and stamped by the applicant or their representative.

Note the contradiction a careful reader will spot: the form asks you to tick "inside Syria" or "outside Syria" for hosting, while the technical conditions require inside-Syria hosting for patient data. In practice, a health-data app ticks "inside Syria"; the "outside" box exists for apps whose data does not fall under that requirement. Ask before you tick.

## Annex 2: required documents

- The application form completed on the Ministry-approved template in Annex 1.
- A **valid copy of the commercial register** — for companies only.
- A **list of names, qualifications and contact details** with an ID photo for each of: app owner, general/executive director, app developer, data protection officer, scientific officer.

| Job title | Name | Qualification | Nationality | Contact details |
| --- | --- | --- | --- | --- |
| مالك التطبيق (owner) | | | | |
| المدير التنفيذي/العام (director) | | | | |
| مطور التطبيق (developer) | | | | |
| مسؤول حماية البيانات (DPO) | | | | |
| المسؤول العلمي (scientific officer) | | | | |

- A **photograph of the academic qualification** for each of the executive director, the developer, the data protection officer and the scientific officer.
- A **final and effective copy of the employment** covering every active position in the app.
- A document describing **how the app works** (آلية عمل التطبيق).
- A **usage and privacy policy** containing all of: a description of the app and the nature of its work; the entity responsible for it; the target groups; how the app operates; user rights and obligations; the mechanisms that protect users and their information, and privacy; the entity's own rights and obligations; a minors policy; and the regulatory procedures the entity will follow if a user breaches the policy.

That last bullet is a specification, not a suggestion. A privacy policy written for a Western app store will typically not contain a minors policy, a statement of the operator's own rights and obligations, or the internal procedure for a user who breaches the policy. Build the document to this list and let a lawyer review the wording.

## What this means in practice

For a clinic app, in order:

- [ ] Confirm in writing whether your app is in scope — a clinic's internal record system is the open question.
- [ ] Work out the **class** (Annex 3), because it decides whether the committee or the directorate handles you.
- [ ] Appoint a **scientific officer** and a **data protection officer** with the stated qualifications, and prepare their documents.
- [ ] Move hosting **inside Syria** if it is not already, and check what that means for backups.
- [ ] Make sure every medicine, device and facility listed in the app is itself licensed and displayed as licensed.
- [ ] Remove before-and-after imagery and patient testimonials from marketing.
- [ ] If there is an AI feature, put a clinician review step between the model and any clinical claim.
- [ ] Write the privacy policy to the Annex 2 list, in Arabic.
- [ ] Add account identity verification by phone code, if accounts exist.
- [ ] Prepare the database export and the inspection story: the Ministry may ask for both.
- [ ] Diary the **two-year** expiry and submit the renewal at least **30 days** before it.
- [ ] Do not ship version updates to the accredited build without Ministry approval.

The engineering side of several of these is covered elsewhere: [the security audit review](security-audit-review.md) for access control and logging, [production readiness](production-readiness-review.md) for backup, restore and data export, and [the Syrian country note](syria-app-licensing-data-and-selling.md) for the data-protection law, cybercrime retention and selling.

Sources and checks: transcribed on 2 January 2027 from three scanned Ministry of Health PDFs supplied by the user — `Regulatory_Decision_24_T.pdf` (5 pages), `Annex_1.pdf` (1 page) and `Annex_2.pdf` (1 page). The scans carry no text layer that extracts cleanly, so each page was rendered at 150 dpi and read as an image; the English is my translation of the Arabic original, and the Arabic terms are given where the wording matters. Annex 3 (the class definitions) was not supplied and is therefore unverified. The PDFs are not stored in this repository: this is a summary with quotation, not a certified copy, and the Arabic original in the Official Gazette is the authoritative text. Nothing here was checked with the Ministry, and no lawyer reviewed it.
