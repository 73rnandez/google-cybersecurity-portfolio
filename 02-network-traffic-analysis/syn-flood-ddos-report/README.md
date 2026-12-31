# Cybersecurity Incident Report: TCP SYN Flood DDoS Attack

## Attack Identification
Packet sniffer logs showed an abnormally high volume of **TCP SYN** requests targeting the company's public web server from an unfamiliar IP address, resulting in HTTP connection timeout errors for legitimate visitors. This traffic pattern indicates a **TCP SYN Flood Denial-of-Service (DoS/DDoS)** attack.

---

## Technical Mechanism: How the Attack Causes Failure
Normally, a client and web server establish a connection via the **TCP Three-Way Handshake**:
1. **SYN (Synchronize):** The client sends a `SYN` packet to initiate a session.
2. **SYN-ACK (Synchronize-Acknowledge):** The server allocates connection resources, replies with `SYN-ACK`, and waits for confirmation.
3. **ACK (Acknowledge):** The client sends `ACK`, completing the handshake.

During this SYN flood, the attacker transmitted rapid `SYN` packets using **spoofed source IP addresses**. Because the return addresses were unreachable or fake, the server's `SYN-ACK` replies went unanswered and the final `ACK` never arrived. Half-open connections filled the server's connection queue and exhausted memory, preventing legitimate customers from accessing the site.

---

## Business Impact & Containment
* **Business Impact:** Direct e-commerce revenue loss during downtime, erosion of customer trust, and potential SLA or regulatory penalties.
* **Immediate Containment:** Temporarily took the web server offline to clear the half-open connection queue and blocked the attacking source IP at the firewall.
* **Long-Term Mitigation Note:** Blocking a single IP address is only a temporary fix because attackers can rotate spoofed source IPs. Permanent resilience requires **SYN cookies**, connection rate-limiting, and upstream DDoS scrubbing/WAF protection.
