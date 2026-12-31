# Financial Institution Risk Register

## Operational Environment
* **Organization Profile:** Coastal commercial and retail bank operating under strict financial regulations (including daily Federal Reserve cash reserve requirements).
* **Workforce & Footprint:** 100 on-premise employees and 20 remote employees handling financial systems and customer records.
* **Customer Base:** 2,000 individual accounts and 200 commercial accounts, marketed alongside a professional sports team and 10 local community businesses.

---

## Asset Risk Register
*Scoring Scale: Likelihood (1 = Rare, 2 = Likely, 3 = Certain) x Severity (1 = Low, 2 = Moderate, 3 = Catastrophic) = Priority Score (1-9).*

| Asset | Risk | Vulnerability / Description | Likelihood | Severity | Priority |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Funds & Data** | Business Email Compromise (BEC) | An employee is tricked via phishing into sharing confidential information. | 3 | 3 | **9 (Critical)** |
| **Funds & Data** | Financial Records Leak | A database server containing backed-up data is publicly accessible. | 3 | 3 | **9 (Critical)** |
| **Funds & Data** | Compromised User Database | Customer data is poorly encrypted at rest or in transit. | 2 | 3 | **6 (High)** |
| **Funds & Data** | Physical Theft | The bank's safe is left unlocked during or after operating hours. | 2 | 3 | **6 (High)** |
| **Funds & Data** | Supply Chain Disruption | Operational or cash delivery delays caused by severe weather / natural disasters. | 1 | 2 | **2 (Low)** |

---

## Key Takeaways
1. **Immediate Remediation Priorities (Score 9):** Misconfigured backup database permissions and social engineering defenses require immediate technical and procedural controls due to high likelihood and catastrophic regulatory/financial impact.
2. **Defense-in-Depth Priorities (Score 6):** Enforcing strong encryption standards for customer databases and strict physical dual-custody procedures for the vault mitigate high-severity exposure.
