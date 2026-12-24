---
title: PythonAnywhere - Rules and Compliance
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# PythonAnywhere - Rules and Compliance

This guide consolidates every rule, restriction, and obligation your app must follow when hosted on PythonAnywhere. It is based on the **PythonAnywhere Terms and Conditions (v2, effective May 10, 2018)** and the incorporated **Amazon Acceptable Use Policy**. **Read this guide in full before deploying your app.**

---

## Table of Contents

1. [Introduction & Legal Framework](#1-introduction--legal-framework)
2. [Prohibited Content & Activities (The Absolute Bans)](#2-prohibited-content--activities-the-absolute-bans)
3. [Your Content: Ownership, Rights & Compliance](#3-your-content-ownership-rights--compliance)
4. [Technical & Resource Limits (By Plan Type)](#4-technical--resource-limits-by-plan-type)
5. [Security & Account Responsibility](#5-security--account-responsibility)
6. [Cooperation & Monitoring](#6-cooperation--monitoring)
7. [Backups: Your Sole Responsibility](#7-backups-your-sole-responsibility)
8. [Termination, Suspension & Account Deletion](#8-termination-suspension--account-deletion)
9. [Data Protection & GDPR Compliance](#9-data-protection--gdpr-compliance)
10. [Additional Important Details](#10-additional-important-details)
11. [Quick Reference Checklist](#11-quick-reference-checklist)

---

## 1. Introduction & Legal Framework

### 1.1 The Binding Contract

By registering for a PythonAnywhere account, you enter into a legally binding contract with PythonAnywhere LLP. This contract is governed by the Terms and Conditions available at `https://www.pythonanywhere.com/terms_v2/`.

### 1.2 Two Layers of Rules

Your app must comply with **two sets of rules**:

| Layer | Document | Scope |
| :--- | :--- | :--- |
| **Primary** | PythonAnywhere Terms & Conditions | All aspects of using the platform |
| **Incorporated** | Amazon Acceptable Use Policy (AWS AUP) | Prohibited content and activities, as PythonAnywhere runs on AWS infrastructure |

### 1.3 Important Definitions

| Term | Definition |
| :--- | :--- |
| **"Your Content"** | Content which you (a) run on the Services, (b) cause to interface with the Services, or (c) upload to the Services; or otherwise transfer, process, use or store (or permit others to) in connection with the Services |
| **"Content"** | Information, documents, text, software, music, sound, photographs, graphics, video, messages and other materials of any kind and in any form |
| **"Exceptional Circumstances"** | Where: we have reason to believe this contract has been breached; it is necessary to protect us or others; a criminal offence may have been committed; to respond to claims of third-party rights breaches; required by law/police; or your account is targeted by denial-of-service, hacking, or other malicious activities |
| **"Regulation"** | All applicable laws, statutes, regulations, standards, or codes of conduct |
| **"Data Protection Laws"** | All applicable data protection and privacy laws, including the GDPR |

### 1.4 Changes to Terms

PythonAnywhere may change these terms at any time. They will post notice on their website before changes take effect. **If you continue using the Services after changes take effect, you are bound by them**. Consumers with paid accounts who disagree with non-minor changes can terminate and receive a refund for advance payments.

---

## 2. Prohibited Content & Activities (The Absolute Bans)

**These are zero-tolerance violations.** Your app **must not** engage in, facilitate, or allow others to engage in any of the following:

### 2.1 Illegal or Fraudulent Activity
- Any activity that violates any applicable law, regulation, or legal requirement

### 2.2 Violating the Rights of Others
- Infringing upon intellectual property, privacy, publicity, or other rights of third parties

### 2.3 Violence, Terrorism, or Serious Harm
- Threatening, inciting, promoting, or actively encouraging violence, terrorism, or other serious harm

### 2.4 Child Sexual Exploitation or Abuse
- **Any** content or activity that promotes child sexual exploitation or abuse. This is a strict zero-tolerance policy.

### 2.5 Security Violations
- Violating the security, integrity, or availability of any user, network, computer or communications system, software application, or network/computing device

### 2.6 Spam
- Distributing, publishing, sending, or facilitating the sending of unsolicited mass email or other messages, promotions, advertising, or solicitations ("spam")

### 2.7 Additional Prohibited Content (Based on AWS AUP)
- Sexually obscene content
- Libelous, defamatory, or fraudulent content
- Discriminatory or abusive content toward any individual or group

### 2.8 Investigation & Enforcement
PythonAnywhere **may investigate any suspected violation** and **remove or disable access to any content or resource** that violates this Policy. You **must cooperate** to remedy any violation.

---

## 3. Your Content: Ownership, Rights & Compliance

### 3.1 Ownership & Rights
**You (or your licensors) must own all right, title, and interest in and to Your Content**. Your Content **must not infringe any third-party intellectual or other rights**.

### 3.2 Legal Compliance
You must comply with **all Regulations** in relation to the Services, including **Data Protection Laws** (e.g., GDPR).

### 3.3 No Re-publishing After Removal
If PythonAnywhere removes, suspends, or deletes Your Content (e.g., for violating terms), **you must not attempt to re-publish or re-send it using their Services**.

### 3.4 Access & Disclosure in Exceptional Circumstances
PythonAnywhere may **access, copy, preserve, disclose, remove, suspend, or delete** any Content in the event of **Exceptional Circumstances** concerning that Content.

### 3.5 Sole Responsibility
**You bear sole legal and other responsibility** for the development, content, operation, maintenance, and use of Your Content. PythonAnywhere does not, and is not obliged to, check Your Content.

### 3.6 No Misrepresentation
You must not misrepresent or embellish your relationship with PythonAnywhere. You cannot express or imply that they support, sponsor, endorse, or contribute to you or your business, except as expressly permitted.

---

## 4. Technical & Resource Limits (By Plan Type)

### 4.1 General Rule
**You must observe the storage, CPU, bandwidth, and other limitations** specified when you ordered. If such limits are exceeded, PythonAnywhere is entitled to **suspend, end, or impose extra charges**.

### 4.2 Free Account Limits

| Resource | Free Account Limit |
| :--- | :--- |
| **Web Apps** | **1 web application** (Flask, Django, or any WSGI-based app) |
| **Web App URL** | `your-username.pythonanywhere.com` |
| **Web Workers** | 1 web worker |
| **Interactive Consoles** | Up to **2 consoles** |
| **Scheduled Tasks** | **1 daily scheduled task** (for accounts created before Jan 15, 2026) |
| **CPU Allowance** | **100 CPU-seconds per day** (some sources mention 5,000 seconds—check current plan page) |
| **Storage** | **512 MiB** disk quota |
| **Outbound Internet** | **Restricted** to an **allowlist** (proxy-based) |
| **SSH Access** | **Not available** |
| **Web App Expiry** | Web apps stop running after **1 month of inactivity** (must log in and renew) |
| **Account Inactivity** | Account may be deleted after **6 months of inactivity** |

### 4.3 Paid Account Limits (Approximate)

| Resource | Paid Account (Beginner/Hacker) |
| :--- | :--- |
| **CPU Allowance** | **5,000 CPU-seconds per day** for consoles, scheduled tasks, and always-on tasks |
| **Storage** | **5 GB** |
| **Outbound Internet** | **Unrestricted** |
| **Web Apps** | More than one (depends on plan) |
| **Custom Domains** | Supported |

### 4.4 CPU & Performance Limits

- **Soft CPU Limit**: PythonAnywhere imposes a **soft limit** on CPU resources. Paying users get higher limits than free users.
- **Tarpit**: If you exceed CPU limits, your processes may be **throttled** (put in a "tarpit").
- **10x Over-limit**: If you exceed the CPU limit by more than 10 times, PythonAnywhere **reserves the right to kill your processes**.
- **Request Handling (Free)**: Free accounts get one process that handles requests one at a time. If a request takes 0.2 seconds, you can handle ~5 requests/second = ~432,000 hits/day.
- **RAM Limit**: If a process exceeds the memory limit, it will be **killed**. You will normally receive an email about this. The in-memory size limit is **3GB**.
- **Scheduled Task Duration**: Each task can run for up to **12 hours** (may run somewhat longer).

### 4.5 Database Limits
- Database size **does not count against** the file storage quota.
- However, you should keep your DB storage below the size of your available file storage space.

---

## 5. Security & Account Responsibility

### 5.1 Your Security Obligations

| Obligation | Details |
| :--- | :--- |
| **Keep Login Details Confidential** | You must keep any login details confidential. PythonAnywhere may change these at any time for good reason |
| **Take Reasonable Security Steps** | Promptly implement **antivirus software**, **updates**, and **security patches** |
| **Notify Breaches Immediately** | Notify PythonAnywhere **immediately** of any actual or suspected security breaches |
| **Comply with Security Checks** | Comply with PythonAnywhere's reasonable security checks |
| **Responsible for All Users** | You are responsible for all persons who use your password or other log-in details to access the Services, **whether authorized or not** (unless PythonAnywhere is at fault) |
| **Maintain Security of Your Content** | Take your own steps to maintain appropriate security of Your Content, which may include using **encryption technology** and **routine archiving** |

---

## 6. Cooperation & Monitoring

### 6.1 Provide Information
You must provide information or other materials related to Your Content (**including copies of any client-side applications**) as reasonably requested to verify your compliance.

### 6.2 Allow Monitoring
PythonAnywhere **may monitor the external interfaces (e.g., ports) of Your Content** to verify your compliance. You must not block or interfere with this monitoring, but you may use encryption technology or firewalls to keep Your Content confidential.

### 6.3 Cooperate on Issues
You will reasonably cooperate with PythonAnywhere to identify the source of any problem with the Services that they reasonably believe may be attributable to Your Content.

---

## 7. Backups: Your Sole Responsibility

**This is critical.** PythonAnywhere explicitly disclaims liability for data loss.

| Rule | Details |
| :--- | :--- |
| **No Guarantee of Backups** | PythonAnywhere may make their own backups, but they **cannot guarantee** that they will do so, or that backups will be made with the frequency you require, or that they will successfully recover Your Content |
| **Your Responsibility** | It is **your responsibility** to make appropriate backups of **all** Your Content that you wish to save |
| **No Liability** | PythonAnywhere is **not legally responsible** for any loss or damage to Your Content which could have been prevented if you had made your own backups |
| **Risk of Loss** | There is a risk that Your Content may be **irretrievably damaged or lost** if there is a fault or on suspension or termination |

---

## 8. Termination, Suspension & Account Deletion

### 8.1 Exceptional Circumstances (Immediate Suspension/Termination)

PythonAnywhere may suspend or terminate your account **without refund** in **Exceptional Circumstances**:

| Ground | Details |
| :--- | :--- |
| **Breach of Contract** | Reasonable belief that this contract has been breached |
| **Protection** | Necessary or appropriate to protect PythonAnywhere or others |
| **Criminal Offence** | Belief that a criminal offence may have been committed |
| **Third-Party Rights** | To respond to claims of breaches of third-party rights |
| **Legal Requirement** | Required by law or requested by police/other authorities |
| **Malicious Activity** | Your account has become the target of denial-of-service, hacking, or other malicious activities |

### 8.2 Termination Without Cause
PythonAnywhere may also end this agreement **at any time without cause** by giving you notice by email. In this case, they will provide a **refund** for any fees already paid that relate to the period after termination.

### 8.3 Consequences of Termination

| Consequence | Details |
| :--- | :--- |
| **Services Stop** | PythonAnywhere will immediately stop supplying, and terminate access to, the relevant Services |
| **Data Deletion** | PythonAnywhere is entitled to **irretrievably delete Your Content after 14 days** following termination (subject to GDPR provisions) |
| **Licenses Terminate** | All licenses granted by PythonAnywhere terminate |
| **Fees Remain Payable** | Any fees due remain payable |
| **Accrued Rights** | Accrued rights and liabilities will be unaffected |

### 8.4 Inactivity Deletion
PythonAnywhere **may irretrievably delete Your Content if your account has been inactive for six months**. You should make a backup of any Content that you wish to save.

### 8.5 Free Account Web App Expiry
For free accounts, web apps and scheduled tasks will **stop running after a while if you don't log in**. Free web apps expire after **1 month** of inactivity and require clicking a "Renew" button.

### 8.6 Termination by You
If you are on a chargeable service and wish to terminate, the termination will take effect at the end of the period for which you have paid in advance. **There will be no refund** (except for Consumer cooling-off rights).

---

## 9. Data Protection & GDPR Compliance

### 9.1 Your Role: Data Controller
You are the **data controller** for any personal data included within Your Content. PythonAnywhere acts as your **data processor**.

### 9.2 PythonAnywhere's Obligations as Data Processor

| Obligation | Details |
| :--- | :--- |
| **Process in Accordance with Law** | Process the Data in accordance with Data Protection Laws |
| **Process Only as Necessary** | Process the Data only so far as is necessary for performing obligations under this agreement |
| **Process Only on Written Instructions** | Process the Data only on your written instructions |
| **No Unauthorized Transfer** | Not transfer Data outside the European Economic Area except to entities certified under the EU-US Privacy Shield Framework |
| **Maintain Security Measures** | Maintain technical and organizational security measures (including encryption, pseudonymisation, resilience of processing systems, backing up personal data, and testing) |
| **Sub-processor Consent** | Not subcontract any processing of Data without your prior written consent |
| **Assistance** | Take reasonable steps to assist you in complying with your obligations (e.g., responding to subject access requests, carrying out DPIAs) |
| **Data Deletion/Return** | On termination, at your option, either delete or return all Data to you (you must tell them within 14 days of termination if you want the Data returned) |

### 9.3 Sub-processors
You consent to PythonAnywhere appointing **Amazon AWS** as a sub-processor. You will be given at least 14 days' notice of any new sub-processor, and you have the right to object.

### 9.4 GDPR Compliance Note
PythonAnywhere's US-based systems are **fully GDPR-compliant** thanks to the EU-US Privacy Shield Framework. They also offer an EU-hosted service (`eu.pythonanywhere.com`) for users who want all data kept inside the EU.

---

## 10. Additional Important Details

### 10.1 No Service Guarantees
PythonAnywhere does not promise that:
- The Services will be **uninterrupted, secure, or error-free**
- Any Content will be **complete, accurate, secure, up to date, received or delivered correctly or at all**
- Particular results will be achieved

### 10.2 Third-Party Goods/Services
In the case of third-party goods or services which PythonAnywhere supplies, you undertake to comply with any **third-party licenses or end-user agreements**.

### 10.3 Liability Limits
- PythonAnywhere's total liability is **limited to £100 or the total fees payable by you in the 12 months** before the event(s) complained of, whichever is higher
- PythonAnywhere is **not liable** for economic losses (including loss of revenues, profits, contracts, business)
- **You will indemnify** PythonAnywhere against all claims and liabilities directly or indirectly related to Your Content, your use of the Services, or breach of this agreement

### 10.4 Confidential Data
You must not use, or disclose, any **Confidential Data** received from the other party. "Confidential Data" means Content identified as, or which clearly is intended to be, confidential.

### 10.5 Bug Bounty
PythonAnywhere offers a bounty for **responsibly disclosed bugs**. Report vulnerabilities such as OS-level privilege escalation in consoles, web apps, Jupyter notebooks, and scheduled/always-on tasks.

### 10.6 Custom Domains
If you use a custom domain, your website will be suspended if it violates terms.

### 10.7 Annual Plans
Annual plans give you **12 months for the price of 10**.

---

## 11. Quick Reference Checklist

Use this checklist before deploying your app:

| Category | Requirement | Status |
| :--- | :--- | :--- |
| **☐ Prohibited Content** | No illegal, fraudulent, harmful, violent, or child-exploitative content. No spam. No adult content. No defamatory/abusive content. | ☐ |
| **☐ Intellectual Property** | You own or have licenses for all content. No infringement of third-party rights. | ☐ |
| **☐ Resource Limits** | Within CPU, bandwidth, storage, and web app limits of your plan. Free: 1 web app, 512MiB, 100 CPU-sec/day. | ☐ |
| **☐ Security** | Keep credentials secure. Implement antivirus/updates. Report breaches immediately. | ☐ |
| **☐ Cooperation** | Provide information and allow monitoring when requested. | ☐ |
| **☐ Backups** | Regular backups of all data are your responsibility. | ☐ |
| **☐ Legal Compliance** | Comply with all laws, including data protection regulations (GDPR). | ☐ |
| **☐ Data Protection** | You are the data controller; PythonAnywhere is the data processor. Ensure GDPR compliance. | ☐ |
| **☐ Inactivity** | Log in regularly. Free web apps expire after 1 month; accounts inactive for 6 months may be deleted. | ☐ |
| **☐ No Misrepresentation** | Do not imply PythonAnywhere endorses you. | ☐ |
| **☐ Confidentiality** | Protect Confidential Data. | ☐ |

---

## Final Warning

> **PythonAnywhere may investigate any suspected violation, and remove or disable access to any content or resource that violates this Policy**.

If you are unsure which specific rule your app is violating, review the **Amazon Acceptable Use Policy** in full (`http://aws.amazon.com/aup/`), check your resource usage against your plan's limits, and contact PythonAnywhere support at **support@pythonanywhere.com** for clarification.

**Print or save this guide** for future reference, as the terms may change.
