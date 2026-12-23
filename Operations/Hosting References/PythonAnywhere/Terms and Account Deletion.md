---
title: PythonAnywhere - Terms and Account Deletion
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# PythonAnywhere - Terms and Account Deletion

## Contents

- [Based on Real Experience — A Complete Reference](#note-section-1)
- [Part 1: Understanding the Terms of Service — The Foundation](#note-section-2)
- [Part 2: The Phishing Prohibition — Zero Tolerance Policy](#note-section-3)
- [Part 3: How to Avoid Violating the Terms — A Practical Checklist](#note-section-4)
- [Part 4: What Happens When Your Account Is Deleted](#note-section-5)
- [Part 5: How to Appeal — Your Only Course of Action](#note-section-6)
- [Part 6: Understanding the "No Evidence" Problem](#note-section-7)
- [Part 7: Important Changes and Updates You Should Know](#note-section-8)
- [Part 8: Best Practices Summary — Your Survival Guide](#note-section-9)
- [Part 9: Final Thoughts — What This All Means for You](#note-section-10)
- [Appendix: Quick Reference Card](#note-section-11)


<a id="note-section-1"></a>

## Based on Real Experience — A Complete Reference

---

<a id="note-section-2"></a>

## Part 1: Understanding the Terms of Service — The Foundation

### 1.1 What You Agree to When You Sign Up

When you register for a PythonAnywhere account, you enter into a legally binding contract governed by their Terms and Conditions (effective 10 May 2018). These terms are available in **English only**, and you are advised to print or save them for future reference as PythonAnywhere does not keep a file copy specific to your dealings.

The terms apply to **both free and paid accounts** equally. Whether you pay $5/month or use the free tier, the same rules govern your conduct.

### 1.2 Key Definitions You Must Know

| Term | Meaning |
|------|---------|
| **"Content"** | Information, documents, text, software, music, sound, photographs, graphics, video, messages, and other materials of any kind |
| **"Your Content"** | Content you run on the Services, cause to interface with the Services, upload to the Services, or otherwise transfer, process, use, or store |
| **"Exceptional Circumstances"** | Situations where PythonAnywhere has reason to believe the contract has been breached, a criminal offence may have been committed, or your account has become the target of malicious activities |

### 1.3 The "Exceptional Circumstances" Clause — Your Account Can Be Deleted Without Warning

This is perhaps the **most important clause** to understand. Under Section 1.5 of the terms, "Exceptional Circumstances" include:

1. **Suspected breach of contract** — even if unproven
2. **Necessary or appropriate to protect PythonAnywhere or others**
3. **Suspected criminal offence**
4. **Response to claims of breaches of third-party rights**
5. **Legal requirements or police/authority requests**
6. **Your account becoming the target of DDoS, hacking, or other malicious activities**

**Practical implication**: PythonAnywhere does not need to prove you violated the terms before taking action. A reasonable belief is sufficient. This is why accounts can be deleted "without prior notice and without a reason" — the terms explicitly grant them this discretion.

---

<a id="note-section-3"></a>

## Part 2: The Phishing Prohibition — Zero Tolerance Policy

### 2.1 What the Terms Say About Phishing

PythonAnywhere's position on phishing is **absolute and non-negotiable**. As stated in their official forum response:

> *"We disabled your account and web app because it was a phishing site which is not permitted by our terms of service. We do not permit phishing sites on PythonAnywhere and if we see phishing, we disable the site and lock the account."*

### 2.2 What Constitutes "Phishing" in Their View

Phishing is broadly defined as creating websites that impersonate legitimate institutions (banks, streaming services, delivery companies, email providers, etc.) to trick users into revealing sensitive data such as:

- Passwords and login credentials
- Credit card numbers
- Social security numbers
- Other personal identifiable information

**Examples of actual phishing sites deleted from PythonAnywhere**:
- `netflixlogin.pythonanywhere.com` — a Netflix credential harvester
- `ultimate.pythonanywhere.com` — a webmail credential phishing site
- `ramazsupport.pythonanywhere.com` — flagged as "VALID PHISH" on PhishTank
- `soygmail.pythonanywhere.com/login` — a Gmail impersonation attempt

### 2.3 How Phishing Is Detected

Your account can be flagged for phishing through multiple channels:

1. **External reporting services** — Platforms like PhishTank, Scamadviser, and Email Veritas actively scan and report phishing domains
2. **User complaints** — Visitors who encounter suspicious login pages often report them
3. **Automated scanning** — PythonAnywhere's internal systems may detect patterns consistent with phishing (fake login pages, credential harvesting forms, etc.)
4. **Third-party security services** — Companies like Hudson Rock monitor domains for phishing indicators

### 2.4 The Critical Point: You May Never Know What Triggered the Flag

This is the **most frustrating aspect** — and it's by design. PythonAnywhere does not typically share specific evidence of what triggered a phishing flag. This is not necessarily malicious; it's a common security practice to avoid helping malicious actors understand how they were detected.

> **Your experience reflects this reality**: Your account was deleted for phishing, but no specific code or site was highlighted. This is consistent with their standard operating procedure.

---

<a id="note-section-4"></a>

## Part 3: How to Avoid Violating the Terms — A Practical Checklist

### 3.1 Content and Application Rules

| ✅ **DO** | ❌ **DO NOT** |
|-----------|---------------|
| Host legitimate web applications (Flask, Django, WSGI-based apps) | Host any site that mimics or impersonates another service or brand |
| Run personal projects, academic work, or small-business websites | Create fake login pages, credential harvesters, or any form of phishing |
| Use the platform for learning and experimentation | Send chain letters, junk mail, spam, or unsolicited messages |
| Keep your code clean and secure (no SQL injection, XSS vulnerabilities) | Submit libelous, harassing, or threatening content |
| Use properly licensed code and media | Infringe on third-party intellectual property (copyrights, trademarks, patents) |

### 3.2 Account Security Requirements

| ✅ **DO** | ❌ **DO NOT** |
|-----------|---------------|
| Keep your contact and payment information accurate and up-to-date | Share your login credentials with anyone |
| Use a strong, unique password | Use weak or reused passwords |
| Promptly install security patches for any software you run | Ignore security vulnerabilities in your code |
| Report any suspected security breaches immediately | Assume "it won't happen to me" |

### 3.3 Resource Usage and Technical Compliance

| ✅ **DO** | ❌ **DO NOT** |
|-----------|---------------|
| Use resources reasonably for your application's needs | Run cryptocurrency miners (CPU usage is tracked specifically for this) |
| Schedule background tasks appropriately | Run 100% CPU usage 24/7 |
| Use HTTPS (PythonAnywhere enforces this for paid plans) | Attempt to bypass network restrictions |
| Adhere to the Amazon Acceptable Use Policy (since PythonAnywhere runs on AWS) | Launch network attacks or run open proxies |

### 3.4 Legal and Regulatory Compliance

| ✅ **DO** | ❌ **DO NOT** |
|-----------|---------------|
| Comply with all applicable data protection laws (GDPR, CCPA, etc.) | Store passwords in plain text — always hash (bcrypt, Argon2) |
| Post a clear Privacy Policy on your site if you collect personal data | Log users' full IP addresses for longer than necessary |
| Provide users with rights to access, correct, and delete their data | Process sensitive data without proper safeguards |
| Use third-party payment processors (Stripe, PayPal) for financial transactions | Handle credit card data directly (PCI-DSS compliance is complex) |

### 3.5 Special Warning: Educational/Testing Phishing Pages

**This is a common trap.** If you're a student or security researcher testing phishing awareness or building educational demonstrations:

- **DO NOT** host any functional login form that could be mistaken for a real service
- **DO NOT** use real brand names, logos, or visual designs that mimic legitimate companies
- **DO** use clear disclaimers on every page: "THIS IS A DEMONSTRATION — DO NOT ENTER REAL CREDENTIALS"
- **DO** password-protect your demo site
- **DO** consider using a local development environment instead

Even well-intentioned educational content can be flagged by automated scanners as phishing.

---

<a id="note-section-5"></a>

## Part 4: What Happens When Your Account Is Deleted

### 4.1 The Immediate Consequences

When PythonAnywhere detects a phishing site, the response is swift:

1. **Website is disabled** — Your web app goes down immediately
2. **Account is locked** — You cannot log in
3. **Password recovery may not work** — As reported by affected users, the password recovery option may fail to send emails
4. **No prior warning** — The account is disabled without notice

### 4.2 The "Why" Behind This Approach

According to PythonAnywhere's blog, "bad actors set up fraudulent and abusive accounts – for example, phishing sites". The costs of identifying and taking down this kind of content have been manageable, but the response must be immediate to prevent harm to victims.

They also limit outbound Internet access for free accounts specifically because "when we did so back in the early days, hackers had a field day".

### 4.3 Important: This Applies to Both Free and Paid Accounts

**Your account status does not protect you.** As documented in the forums, even a user who paid for the $5 plan the previous day and added a custom domain had their account disabled for phishing.

> **Key takeaway**: Paying for an account does not grant immunity from the terms. The same zero-tolerance policy applies to everyone.

---

<a id="note-section-6"></a>

## Part 5: How to Appeal — Your Only Course of Action

### 5.1 The Appeal Process

If your account has been deleted, your only option is to contact PythonAnywhere directly:

**Email**: `support@pythonanywhere.com`

**Note**: There is **no appeals form, no automated process, and no phone support**. Email is the only channel.

### 5.2 The Email You Should Send

Based on the situation you've described, here is a comprehensive appeal template:

---

**Subject: Appeal for Account Reinstatement – [Your Username]**

Dear PythonAnywhere Support Team,

My account (`[Your Username]`) was recently deleted, and I was informed that the reason was phishing. I am writing to respectfully appeal this decision.

**Understanding the Situation:**
I was not provided with specific details about what triggered the phishing flag, so I cannot pinpoint the exact cause. However, I want to be completely transparent about my use of the platform.

**My Use Case:**
[Describe honestly what your project actually did. Examples:]
- "I was building a Flask application for [purpose]."
- "I was testing a login system for a personal project."
- "I was following a tutorial on user authentication."

**Acknowledgment:**
I understand that PythonAnywhere has a zero-tolerance policy against phishing, and I take this seriously. If I unknowingly violated any term — whether through my code, a compromised account, or any other means — I sincerely apologize.

**My Commitment:**
If my account is reinstated, I commit to:
1. Reviewing all my code and removing anything that could be misconstrued as phishing
2. Ensuring my applications are clearly labeled and legitimate
3. Following all terms of service going forward
4. Cooperating fully with any investigation

**Request:**
I respectfully request that you reconsider the deletion of my account. I am happy to provide any additional information or access that would help with your review.

Thank you for your time and consideration.

Sincerely,
[Your Full Name]
[Your Email Address]
[Your Username]

---

### 5.3 Critical: The 2026 Support Policy Change

**This is extremely important and may affect your ability to get a response.**

Starting in **January 2026**, PythonAnywhere made significant changes to free account support:

| **Before January 2026** | **After January 2026** |
|--------------------------|------------------------|
| Direct support for all accounts | **Community-powered support** for free accounts — no direct support |
| Free accounts could email support | Free accounts are directed to **forums and community resources** |
| Personal responses from the team | Help pages, tutorials, and community forums |
| 3-month web app expiry | **1-month web app expiry** for unused apps |

**What this means for you**:
- If you are a **free account user**, you may **not receive a response** to your appeal email
- If you are a **paid user**, direct support should still be available
- The community forums are now the primary support channel for free users

**If you don't get a response**, this is likely why — not because your appeal was rejected, but because the support structure has changed.

### 5.4 Paid Account Refund Option

If you were a **paid user** and your appeal is rejected, you may be eligible for a refund:

- All paid plans come with a **30-day money-back guarantee**
- You can cancel at any time
- Email `support@pythonanywhere.com` to request a refund (subject: "Refund request – [Your Username]")

### 5.5 Free Account: Creating a New Account

If your appeal is unsuccessful or you don't receive a response, free users have an alternative:

- You can **create a new account** with a different username and email
- You can request deletion of the old account if you want to retain the same username
- **However**: If you recreate the same content that got you flagged, you will likely be flagged again

---

<a id="note-section-7"></a>

## Part 6: Understanding the "No Evidence" Problem

### 6.1 Why They Don't Share Evidence

It's understandable to be frustrated that you weren't shown what triggered the flag. However, there are legitimate reasons for this:

1. **Security through obscurity** — Revealing detection methods helps malicious actors evade them
2. **Legal liability** — Sharing specifics could expose PythonAnywhere to legal claims
3. **Operational efficiency** — Investigating every appeal in detail is resource-intensive
4. **Policy discretion** — The terms explicitly allow deletion "without prior notice and without a reason"

### 6.2 What Might Have Triggered the Flag (Even If You Didn't Know)

Even without malicious intent, your site could have been flagged for:

- **A login page that looked too similar to a known service** — even if it was for a personal project
- **A template or code snippet** you copied from a tutorial that happened to resemble a phishing page
- **A compromised account** — someone else may have uploaded content through your account
- **A domain name** that resembled a legitimate service (e.g., `[brand]login.pythonanywhere.com`)
- **External reports** — someone may have reported your site, even incorrectly

### 6.3 The Honest Truth About Appeals

Based on documented cases:

- **Some appeals succeed** — especially if the user can demonstrate good faith and a legitimate use case
- **Many appeals fail** — because phishing is treated as a critical security threat
- **No response is common** — especially for free accounts after January 2026

**Your best chance** is a humble, transparent, and detailed email that takes responsibility while explaining your actual use case.

---

<a id="note-section-8"></a>

## Part 7: Important Changes and Updates You Should Know

### 7.1 Pricing and Tier Changes (January 2026)

PythonAnywhere restructured its pricing for the first time since 2013:

| **Old Tier** | **Old Price** | **New Tier** | **New Price** |
|--------------|---------------|--------------|---------------|
| Hacker | $5/month | Developer | $10/month |
| Web Developer | $12/month | Developer | $10/month |
| Free | $0 | Free | $0 (with reduced features) |

**If you upgrade now**, you may lock in the old $5/month rate.

### 7.2 Free Account Feature Reductions (January 2026)

| **Feature** | **Before** | **After** |
|-------------|------------|-----------|
| Web app expiry | 3 months | 1 month |
| Support | Direct | Community-powered |
| Scheduled tasks | Available | Moved to Developer tier for new users |
| MySQL database | Available | Moved to Developer tier for new users |

### 7.3 System Image Update

If you signed up after 25 March 2025, you're on Ubuntu 22.04 with Python 3.11, 3.12, and 3.13. Older accounts can switch to the new system image from the Account page.

---

<a id="note-section-9"></a>

## Part 8: Best Practices Summary — Your Survival Guide

### 8.1 Before You Deploy Anything

1. **Read the terms** — Not just once, but periodically. They can change
2. **Check your content** — Ask yourself: "Could this be mistaken for something malicious?"
3. **Secure your code** — No vulnerabilities, no exposed credentials, no fake login pages
4. **Use clear branding** — If it's your project, make it obviously yours

### 8.2 While Your Account Is Active

1. **Keep contact information current** — So you can receive important notices
2. **Monitor your account** — Check for unauthorized access or unexpected changes
3. **Respond to communications** — If PythonAnywhere reaches out, reply promptly
4. **Back up your data** — Regularly, so you're never locked out of your work

### 8.3 If You Receive a Warning

- **Take it seriously** — Warnings are rare; they usually skip straight to deletion
- **Investigate immediately** — Find and fix the issue
- **Respond promptly** — Explain what happened and what you're doing about it

### 8.4 If Your Account Is Deleted

1. **Don't panic** — It's frustrating, but there are steps you can take
2. **Send a calm, honest appeal** — Use the template above
3. **Be patient** — Responses may take time (or may not come at all for free accounts)
4. **Consider your alternatives** — If the appeal fails, you may need to use another platform

### 8.5 Alternatives to PythonAnywhere

If your account cannot be reinstated, consider:

- **Heroku** — Similar platform-as-a-service (though they've also reduced free tiers)
- **Render** — Offers a free tier with similar capabilities
- **Railway** — Another PaaS option with a free tier
- **VPS providers** — DigitalOcean, Linode, Vultr (more control, more responsibility)
- **Self-hosting** — If you have the technical capability

---

<a id="note-section-10"></a>

## Part 9: Final Thoughts — What This All Means for You

### 9.1 The Reality of the Situation

PythonAnywhere is a **business**, not a public utility. They have:

- Legal obligations to prevent abuse of their platform
- A responsibility to their upstream provider (AWS)
- A duty to protect other users from malicious activity
- Limited resources, especially for free accounts

Their zero-tolerance policy on phishing is not arbitrary — it's a necessary protection for everyone who uses the platform.

### 9.2 What You Can Control

| **You Cannot Control** | **You Can Control** |
|------------------------|---------------------|
| How PythonAnywhere interprets your content | What content you upload |
| Whether someone reports your site | How clearly you label your projects |
| Their detection algorithms | The security of your code |
| Their support response time | The quality of your appeal |

### 9.3 The Most Important Lesson

> **Even well-intentioned projects can be flagged as phishing.**

A login page for a personal project, a demo authentication system, or even a tutorial-following exercise could trigger automated detection if it resembles a phishing page. The safest approach is to:

1. **Never host anything that looks like a login page for another service**
2. **Use clear, obvious branding** that identifies your project as yours
3. **Add disclaimers** if your project involves authentication
4. **Keep everything obviously non-commercial** if you're on a free account

### 9.4 Moving Forward

If your appeal is unsuccessful:

1. **Learn from the experience** — Understand what might have triggered the flag
2. **Back up your work** — Ensure you have copies of your code
3. **Choose a new platform** — One that better fits your needs
4. **Consider upgrading** — If you need reliable support, a paid plan on any platform is often worth it

If your appeal is successful:

1. **Review all your content** — Remove anything that could be misconstrued
2. **Add clear labeling** — Make it obvious your site is legitimate
3. **Follow the terms strictly** — You may not get a second chance

---

<a id="note-section-11"></a>

## Appendix: Quick Reference Card

### Emergency Contacts

| **Purpose** | **Contact** |
|-------------|-------------|
| Account appeals | `support@pythonanywhere.com` |
| Account deletion requests | `usercare@anaconda.com` |
| Community support (free accounts) | [PythonAnywhere Forums](https://www.pythonanywhere.com/forums/) |
| Help documentation | [help.pythonanywhere.com](https://help.pythonanywhere.com/) |

### Key Terms to Remember

| **Term** | **What It Means** |
|----------|-------------------|
| **Exceptional Circumstances** | PythonAnywhere can act without warning |
| **Phishing** | Impersonating legitimate services to steal credentials |
| **Your Content** | Anything you upload, run, or process |
| **Community-powered support** | No direct support for free accounts (as of Jan 2026) |

---

*This guide is based on PythonAnywhere's Terms and Conditions (effective 10 May 2018), their official blog posts, forum responses, and publicly documented cases. For the most current information, always refer to the official terms at [pythonanywhere.com/terms_v2/](https://www.pythonanywhere.com/terms_v2/).*
