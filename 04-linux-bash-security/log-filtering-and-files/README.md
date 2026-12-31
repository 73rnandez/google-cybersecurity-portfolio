# Linux Log Filtering, Pipes & Filesystem Operations

## Objective
Navigate Linux directory structures, inspect authentication error logs, filter quarterly HR/access reports using `grep` and pipes (`|`), and edit configuration/task notes with `nano`.

---

## Commands & Security Analysis

### 1. Shell Input/Output & Directory Exploration
```bash
echo "hello"
expr 32 - 8
expr 3500 * 12
clear

pwd
ls
cd /home/analyst/logs
head server_logs.txt
```

### 2. Filtering Authentication Errors in `server_logs.txt`
Used `grep` to isolate `error` entries from routine `info` and `warning` events:
```bash
grep error server_logs.txt
```
* **Key Findings:** Identified repeated failed authentication attempts (`The password is incorrect`, `The username is incorrect`) and `Unauthorized access` alerts on `2022-09-28` and `2022-09-29`.

### 3. Auditing Quarterly User Access Reports with Pipes (`|`)
Navigated to `/home/analyst/reports/users` and combined `ls`, `cat`, `grep`, and `wc -l` to audit added/deleted user accounts:
```bash
cd /home/analyst/reports/users

# Filter filenames by quarter and report type
ls | grep Q1
ls | grep access
ls | grep access | wc -l    # Returned 4 quarterly access files

# Search for a specific terminated employee in Q2_deleted_users.txt
grep jhill Q2_deleted_users.txt
# Output: 1025   jhill   Sales

# Filter newly onboarded Human Resources personnel in Q4_added_users.txt
cat Q4_added_users.txt | grep "Human Resources"
# Output:
# 1151   sshah   Human Resources
# 1145   msosa   Human Resources
```

### 4. Editing Files via CLI (`nano`)
```bash
nano tasks.txt
```
