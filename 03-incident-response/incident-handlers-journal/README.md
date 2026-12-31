# Incident Handler's Journal

A chronological log of SOC triage exercises, network packet captures, and threat intelligence investigations.

---

## Entry #1 — Ransomware Incident Triage
* **Date:** January 12, 2026
* **Tools Used:** Incident Response Playbook / Manual Triage
* **Summary:** Investigated a two-stage ransomware event affecting a healthcare organization:
  1. *Detection & Analysis:* Confirmed encryption activity and engaged external incident response specialists.
  2. *Containment, Eradication & Recovery:* Isolated affected endpoints to halt lateral movement and initiated clean system recovery.
* **The 5 W's:**
  * **Who:** Organized cybercriminal group.
  * **What:** Ransomware encryption attack.
  * **When:** Tuesday at 9:00 AM.
  * **Where:** Healthcare organization network.
  * **Why:** Financial extortion via ransom demand (initial access suspected via phishing).
* **Follow-Up Questions:** Verify offline backup integrity for restoration, evaluate phishing/endpoint hardening to prevent recurrence, and follow legal/law-enforcement guidance against paying ransoms.

---

## Entry #2 — Inspecting Packet Captures with Wireshark
* **Date:** January 12, 2026 (Entry #2)
* **Tools Used:** Wireshark
* **Summary:** Analyzed a `.pcap` network capture file in Wireshark to inspect protocol hierarchies, packet headers, and anomalous network conversations.
* **Key Takeaway:** Learned how to filter noisy packet captures to isolate suspicious endpoints and trace session flows visually.

---

## Entry #3 — Live Network Traffic Capture with `tcpdump`
* **Date:** January 12, 2026 (Entry #3)
* **Tools Used:** `tcpdump` (Linux CLI)
* **Summary:** Executed command-line packet captures and applied traffic filters to isolate specific hosts and ports.
* **Key Takeaway:** Built confidence troubleshooting CLI syntax flags and verifying captured packet output step by step.

---

## Entry #4 — Suspicious File Hash Investigation
* **Date:** January 12, 2026 (Entry #4)
* **Tools Used:** VirusTotal / Threat Intelligence Lookup
* **Summary:** Investigated a suspicious email attachment delivered via a phishing campaign using its cryptographic hash.
* **The 5 W's:**
  * **Who:** Unknown threat actor.
  * **What:** Phishing email carrying a malicious attachment with SHA-256 hash:
    `54e6ea47eb04634d3e87fd7787e2136ccfbcc80ade34f246a12cf93bab527f6b`
  * **When / Where / Why:** Delivered to a targeted employee inbox to establish initial access; quarantined and blocked via hash indicators.
