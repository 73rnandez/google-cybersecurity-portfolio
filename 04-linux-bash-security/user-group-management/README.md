# Linux User & Group Account Lifecycle Management

## Objective
Manage user provisioning, secondary group assignments, file ownership transfers, and clean account deprovisioning in a Linux environment.

---

## Commands Executed

```bash
# 1. Provision a new user account
sudo useradd researcher9

# 2. Assign primary and supplementary groups
sudo usermod -g research_team researcher9
sudo usermod -a -G sales_team researcher9

# 3. Transfer file ownership to the new researcher
sudo chown researcher9 /home/researcher2/projects/project_r.txt

# 4. Deprovision the user account and remove orphaned group
sudo userdel researcher9
sudo groupdel researcher9
```

---

## Security Takeaways
* **Role-Based Access Control (RBAC):** Assigning users to specific functional groups (`research_team`, `sales_team`) simplifies permission auditing across shared project directories.
* **Clean Offboarding:** Removing both the user account (`userdel`) and any leftover user-private group (`groupdel`) eliminates orphaned identities.
