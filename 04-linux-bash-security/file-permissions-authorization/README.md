# Linux File Permissions & Authorization Management (`chmod`)

## Objective
Audit file and directory permissions in a shared research environment (`/home/researcher2/projects`) and enforce the **Principle of Least Privilege** using Linux Bash commands.

---

## Audit & Remediation Walkthrough

### 1. Inspect Directory Contents & Hidden Files
Listed all files—including hidden dot-files—along with ownership and permission strings:
```bash
pwd
cd ~/projects
ls -la
```
* **Findings:**
  * Group owner across files: `research_team`
  * Hidden file discovered: `.project_x.txt` (initially `-rw--w----`, granting inappropriate write permissions to both user and group)
  * Publicly writable file discovered: `project_k.txt` (`-rw-rw-rw-`, allowing `other` users to modify the file)
  * Restricted file with excessive group access: `project_m.txt` (`-rw-r-----`, granting `research_team` read access when only the owner should access it)

### 2. Enforce Least Privilege on Files & Directories
Applied targeted `chmod` adjustments and verified changes with `ls -la`:
```bash
# Remove write permission for 'other' users on project_k.txt
chmod o-w project_k.txt

# Remove read permission for the group on restricted file project_m.txt
chmod g-r project_m.txt

# Remove write permissions for user/group and grant read-only access on hidden file .project_x.txt
chmod u-w,g-w,g+r .project_x.txt

# Remove execute permission for the group on the drafts directory
chmod g-x drafts

# Verify updated permissions
ls -la
```

---

## Final Hardened Permission State
* `.project_x.txt` -> `-r--r-----` (Read-only for owner and `research_team`)
* `drafts/` -> `drwx------` (Accessible exclusively by owner `researcher2`)
* `project_k.txt` -> `-rw-rw-r--` (Removed world-writable access)
* `project_m.txt` -> `-rw-------` (Restricted solely to owner `researcher2`)
