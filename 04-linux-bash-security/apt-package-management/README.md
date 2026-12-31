# Linux Software & Package Management (`apt`)

## Objective
Audit installed software packages on a Debian-based Linux workstation and manage network monitoring utilities using the Advanced Package Tool (`apt`).

---

## Commands Executed

```bash
# 1. Audit all currently installed packages and versions
apt list --installed

# 2. Install the nload network traffic monitoring utility
sudo apt install nload

# 3. Verify nload appears in the installed package inventory
apt list --installed | grep nload
```

---

## Security Relevance
Maintaining visibility into installed packages (`apt list --installed`) allows security analysts to spot unauthorized binaries, verify patch levels (such as `openssl`, `openssh-server`, and `tcpdump`), and minimize the system attack surface.
