# Data Leak Assessment & NIST SP 800-53 (AC-6) Mapping

## Incident Summary
A sales manager shared access to an internal-only folder containing unannounced product details, customer analytics, and promotional materials during a team meeting. Access was not revoked afterward, though the team was verbally asked to wait for approval before sharing promotional files. During a video call with an external business partner, a sales representative accidentally shared the link to the **entire internal folder** rather than just the promotional materials, resulting in the partner posting internal company data on social media.

---

## Control Assessment & Review

| Attribute | Details |
| :--- | :--- |
| **Control** | Least Privilege |
| **Issue(s)** | Access to the internal folder was not restricted after the meeting, and external sharing permissions allowed an unauthorized partner to circulate sensitive internal files publicly. |
| **Framework Reference** | **NIST CSF:** `Protect` -> `PR.DS: Data Security` -> `PR.DS-5: Protections against data leaks`<br>**NIST SP 800-53:** `AC-6: Least Privilege` |
| **Recommendations** | 1. Restrict access to sensitive resources based on user role (RBAC).<br>2. Disable external link sharing on internal-only directories.<br>3. Automatically revoke temporary access after a set period.<br>4. Maintain activity logs and regularly audit user privileges. |
| **Justification** | Enforcing least privilege and restricting internal links to authenticated employees prevents accidental external exposure even when human error occurs. |

---

## NIST SP 800-53: AC-6 Reference Breakdown
* **Control:** Provide only the minimal access and authorization required for users to complete a specific task or business function.
* **Discussion:** Enforce processes, user accounts, and roles so users do not operate at privilege levels higher than necessary.
* **Control Enhancements Applied:** Role-based access restrictions, time-bound access expiration, account provisioning logs, and periodic privilege audits.
