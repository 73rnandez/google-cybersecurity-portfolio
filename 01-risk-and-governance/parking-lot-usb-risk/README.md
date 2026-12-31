# Physical Security & Removable Media Risk Analysis

## Scenario Overview
An unidentified USB flash drive found in a hospital parking lot was examined in a sandboxed environment to evaluate potential exposure and insider/external threat vectors.

---

## Threat & Control Breakdown

### 1. Discovered Contents
* **Personal Data:** Private files belonging to an employee ("Jorge") not intended for public disclosure.
* **Sensitive Organizational Data:** Work documents containing Personally Identifiable Information (PII) for hospital personnel alongside confidential day-to-day hospital operational details.

### 2. Attacker Mindset & Exploitation Path
* **Staff Mapping:** Employee timesheets allow an attacker to map reporting lines, shift schedules, and coworker relationships.
* **Targeted Spear-Phishing:** Combining personal details with internal hospital terminology enables highly convincing social engineering—such as impersonating a coworker or family member to harvest credentials or deliver malware.

### 3. Recommended Layered Controls
* **Managerial Control:** Conduct regular security awareness training teaching staff how to spot spear-phishing lures and follow proper procedures for turning in found removable media.
* **Operational Control:** Enforce scheduled endpoint antivirus/EDR scans across all hospital workstations and require encrypted, organization-approved USB drives.
* **Technical Control:** Disable AutoPlay/AutoRun via Group Policy across all corporate endpoints so malicious payloads cannot execute automatically upon insertion.
