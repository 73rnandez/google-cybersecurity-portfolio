# Google Cybersecurity Certificate Portfolio

A structured, end-to-end collection of security audits, risk registers, network traffic analyses, incident response investigations, Linux/Bash administration labs, SQL security queries, and Python automation scripts completed during the **Google Cybersecurity Professional Certificate**.

## Core Competencies & Tools
* **Governance, Risk & Compliance (GRC):** NIST Cybersecurity Framework (CSF), NIST SP 800-53 (`AC-6: Least Privilege`), Risk Registers, Threat & Vulnerability Assessments
* **Network Security & Packet Analysis:** `tcpdump`, Wireshark, TCP/IP, DNS, ICMP, HTTP, DDoS Mitigation (SYN Flood & ICMP Flood)
* **Incident Detection & Response:** Incident Handler's Journal (5 W's), NIST CSF Lifecycle (Identify, Protect, Detect, Respond, Recover), Web Application Forced Browsing Remediation, Threat Intelligence / File Hash Analysis (VirusTotal)
* **Linux & Bash Administration:** File/directory permissions (`chmod`), user & group lifecycle (`useradd`, `usermod`, `chown`, `userdel`, `groupdel`), log filtering (`grep`, pipes, `wc`), package management (`apt`), and filesystem navigation
* **SQL Security Queries (MariaDB):** Schema inspection (`DESCRIBE`), filtering (`WHERE`, `AND`, `OR`, `NOT`, `LIKE`, `BETWEEN`), chronological sorting (`ORDER BY`), and relational table joins (`INNER JOIN`)
* **Security Automation:** Python file parsing, string/list manipulation, and automated IP allow-list management

---

## Repository Structure

### 1. Risk & Governance (`01-risk-and-governance/`)
* **[Data Leak & NIST CSF Assessment](01-risk-and-governance/data-leak-nist-csf/README.md):** Evaluates an accidental internal folder exposure and maps remediations to NIST CSF (`PR.DS-5`) and NIST SP 800-53 (`AC-6: Least Privilege`).
* **[Financial Institution Risk Register](01-risk-and-governance/risk-register/README.md):** Assesses likelihood, severity, and priority scores for critical banking assets under strict regulatory requirements.
* **[Physical Security & USB Risk Analysis](01-risk-and-governance/parking-lot-usb-risk/README.md):** Evaluates an unvetted USB drive scenario using an attacker mindset and layered managerial, operational, and technical controls.

### 2. Network Traffic Analysis (`02-network-traffic-analysis/`)
* **[DNS & ICMP Outage Investigation](02-network-traffic-analysis/dns-icmp-outage-report/README.md):** Analyzes `tcpdump` packet captures to diagnose a UDP port 53 unreachable error affecting `www.yummyrecipesforme.com`.
* **[TCP SYN Flood DDoS Incident Report](02-network-traffic-analysis/syn-flood-ddos-report/README.md):** Investigates abnormal TCP SYN traffic exhausting web server memory and outlines containment and IP spoofing caveats.

### 3. Incident Response (`03-incident-response/`)
* **[E-Commerce Forced Browsing Breach Report](03-incident-response/ecommerce-forced-browsing-breach/README.md):** Full executive summary, timeline, root cause analysis (URL parameter manipulation), and remediation for a 50,000-record PII exposure.
* **[ICMP Flood DDoS NIST Analysis](03-incident-response/icmp-flood-nist-analysis/README.md):** Maps a two-hour internal network outage across all five NIST CSF functions.
* **[Incident Handler's Journal](03-incident-response/incident-handlers-journal/README.md):** Structured SOC investigation logs covering ransomware triage, Wireshark/tcpdump packet inspection, and malicious SHA-256 hash investigation.

### 4. Linux & Bash Security Administration (`04-linux-bash-security/`)
* **[File Permissions & Authorization Management](04-linux-bash-security/file-permissions-authorization/README.md):** Audits file/directory permissions with `ls -la` and enforces least privilege using `chmod` across regular files, hidden files, and directories.
* **[User & Group Account Lifecycle](04-linux-bash-security/user-group-management/README.md):** Provisions users, assigns primary/secondary groups, transfers file ownership (`chown`), and deprovisions accounts cleanly.
* **[Log Filtering & Filesystem Operations](04-linux-bash-security/log-filtering-and-files/README.md):** Investigates authentication errors in `server_logs.txt` and quarterly user access reports using `grep`, pipes (`|`), `wc -l`, `head`, and `nano`.
* **[Linux Package Management with APT](04-linux-bash-security/apt-package-management/README.md):** Audits installed software packages (`apt list --installed`) and manages network utility installations (`nload`).

### 5. SQL Security Queries (`05-sql-security-queries/`)
* **[Employee & Machine Asset Filtering](05-sql-security-queries/asset-and-employee-filtering/README.md):** Queries `machines` and `employees` tables in MariaDB to identify systems requiring OS patches and locate specific office/department personnel.
* **[Security Log & Login Attempt Investigation](05-sql-security-queries/login-attempt-investigation/README.md):** Investigates after-hours failed logins, specific date ranges, international access (`NOT LIKE 'mex%'`), and chronological event sequences.
* **[Relational Table Joins (`INNER JOIN`)](05-sql-security-queries/relational-table-joins/README.md):** Correlates employee records with assigned workstation metadata across `machines` and `employees`.

### 6. Python Security Automation (`06-python-automation/`)
* **[Automated IP Allow-List Updater](06-python-automation/ip-allow-list-updater/README.md):** Python algorithm (`update_allow_list.py`) that parses `allow_list.txt`, strips revoked IP addresses, and updates network access controls automatically.

---

## How to Upload to GitHub in One Step
1. Unzip `google-cybersecurity-portfolio.zip` on your computer.
2. *(Optional)* Copy any of your original PDF files into their matching folders if you also want downloadable PDF versions alongside the Markdown pages.
3. Open your GitHub repository, click **Add file > Upload files**, drag everything inside `google-cybersecurity-portfolio/` into the upload box, and click **Commit changes**.
