# Incident Final Report: E-Commerce Forced Browsing Data Breach

## Executive Summary
* **Incident Date:** December 28, 2022 (7:20 PM PT)
* **Impact Scope:** Unauthorized exposure of Personally Identifiable Information (PII) and financial transaction records for approximately **50,000 customers**.
* **Estimated Financial Impact:** **$100,000** in direct response costs and lost revenue.
* **Status:** Closed following containment, customer notification, and remediation.

---

## Incident Timeline

| Date & Time (PT) | Event |
| :--- | :--- |
| **Dec 22, 2022 — 3:13 PM** | An employee received an extortion email demanding **$25,000 in cryptocurrency** to prevent the release of stolen customer data. Assuming it was spam, the employee deleted the message. |
| **Dec 28, 2022** | The same threat actor sent a follow-up email containing a verified sample of stolen customer records and raised the ransom demand to **$50,000**. |
| **Dec 28, 2022** | The employee escalated the email to the Security Team, which immediately initiated an on-site incident investigation. |
| **Dec 28–31, 2022** | Security analysts audited web server and application access logs to determine the root cause and quantify the exact scope of exfiltrated records. |

---

## Root Cause & Investigation Findings
* **Vulnerability:** Broken Access Control / Insecure Direct Object Reference (IDOR) allowing a **forced browsing attack** on the e-commerce purchase confirmation endpoint.
* **Attack Vector:** By sequentially incrementing the order number parameter inside the purchase confirmation URL string, a single external source scraped thousands of unauthenticated order confirmation pages containing customer PII and payment details.

---

## Response & Remediation
1. **Breach Notification & Support:** Partnered with Public Relations to notify affected customers transparently and provided complimentary identity theft protection services.
2. **Access Control Hardening:** Enforced strict session authentication and authorization checks so users can only view order confirmations tied to their own authenticated account.
3. **URL Allowlisting & Rate Monitoring:** Implemented URL allowlisting rules to block unauthorized parameter enumeration and alert on sequential scraping behavior.
4. **Proactive Testing:** Scheduled routine vulnerability scans and penetration tests against customer-facing web applications.
