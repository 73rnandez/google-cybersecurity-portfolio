# Cybersecurity Incident Report: DNS & ICMP Network Traffic Analysis

## Incident Overview
* **Affected Domain:** `www.yummyrecipesforme.com`
* **Timestamp:** `13:24:32.192571` (reported by users at 1:24 PM)
* **Source IP:** `192.51.100.15`
* **Destination DNS Server IP:** `203.0.113.2` (UDP Port 53)
* **Tools Used:** `tcpdump` packet analyzer

---

## Part 1: Traffic Log Summary
Packet capture inspection using `tcpdump` revealed that a client host sent a DNS `A?` record query (Query ID `35084+`, indicating recursion desired) over **UDP port 53** to resolve `www.yummyrecipesforme.com`. Instead of receiving an IP address response, the DNS server returned an **ICMP Destination Port Unreachable** error for UDP port 53.

Because the host responded at the ICMP layer, the underlying server hardware and network interface were online, indicating that the **DNS daemon/service application itself was offline, crashed, or blocked**.

---

## Part 2: Root Cause Analysis & Next Steps
1. **Detection:** Multiple customers reported being unable to reach `www.yummyrecipesforme.com`. Internal IT reproduced the outage and deployed `tcpdump` to inspect inbound and outbound packets.
2. **Findings:** Confirmed outbound DNS requests (`192.51.100.15` -> `203.0.113.2:53`) were immediately rejected with ICMP port unreachable messages.
3. **Likely Causes:**
   * A misconfiguration or failed software update causing the DNS service to crash.
   * A newly applied host or network firewall rule blocking UDP port 53.
   * Service exhaustion resulting from a targeted Denial-of-Service (DoS) event.
4. **Next Steps:** Verify DNS daemon status on `203.0.113.2`, audit recent configuration/firewall changes on port 53, and restart/restore the DNS service.

---

## Supporting Artifacts
* [`tcpdump-capture.log`](tcpdump-capture.log): Reference packet capture showing DNS resolution and TCP three-way handshake traffic (`[S]`, `[S.]`, `[.]`, `HTTP GET /`).
