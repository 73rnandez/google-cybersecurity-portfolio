# Incident Report Analysis: Internal ICMP Flood DDoS (NIST CSF)

## Incident Summary
An internal network outage lasted approximately **two hours** after a threat actor flooded the network with high-volume **ICMP echo request (ping) packets**, overwhelming internal services and blocking legitimate traffic. The incident management team contained the outage by blocking external ICMP packets at the perimeter, taking non-critical systems offline temporarily, and restoring core network services.

---

## NIST Cybersecurity Framework (CSF) Breakdown

| NIST Function | Incident Analysis & Security Controls |
| :--- | :--- |
| **Identify** | Determined that an ICMP flood DoS attack saturated internal network bandwidth and disrupted access to internal resources. |
| **Protect** | Implemented firewall rate-limiting rules for incoming ICMP packets, enabled **Source IP Verification** (anti-spoofing) on perimeter firewalls, and deployed an IDPS to filter suspicious ICMP payloads. |
| **Detect** | Configured firewall anti-spoofing alerts, IDPS anomaly signatures, and continuous network traffic monitoring to flag abnormal ICMP spikes early. |
| **Respond** | Blocked malicious ICMP traffic, isolated non-critical services, introduced network segmentation to compartmentalize critical servers, analyzed IDS/network logs, and reported findings to leadership and legal authorities. |
| **Recover** | Restored critical network services first once malicious ICMP traffic subsided and IDPS/firewall filters were active, followed by a phased restoration of non-critical systems. |
