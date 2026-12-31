# SQL Security Queries: Authentication & Login Attempt Investigation

## Objective
Analyze the `log_in_attempts` table in MariaDB to detect suspicious authentication activity—including after-hours failed logins, specific incident date windows, and login attempts originating outside Mexico.

---

## Investigation Queries

### 1. Detect After-Hours Failed Login Attempts (`19 rows`)
Filtered for unsuccessful logins (`success = false`) occurring after 6:00 PM (`18:00`):
```sql
SELECT *
FROM log_in_attempts
WHERE login_time > '18:00' AND success = false;
```

### 2. Investigate Early-Morning Logins & Specific Event ID Ranges
```sql
-- Retrieve login attempts before 07:00:00 (5th record: eraab)
SELECT *
FROM log_in_attempts
WHERE login_time < '07:00:00';

-- Filter login attempts with event_id >= 100 (101 rows)
SELECT event_id, username, login_date
FROM log_in_attempts
WHERE event_id >= 100;

-- Narrow down to event_id between 100 and 150 (7th record: tmitchel)
SELECT event_id, username, login_date
FROM log_in_attempts
WHERE event_id BETWEEN 100 AND 150;
```

### 3. Audit Logins on Target Incident Dates (`75 rows`)
```sql
SELECT *
FROM log_in_attempts
WHERE login_date = '2022-05-09' OR login_date = '2022-05-08';
```

### 4. Identify Login Attempts Outside of Mexico (`144 rows`)
Used `NOT LIKE 'mex%'` to capture logins outside both `MEX` and `MEXICO`:
```sql
SELECT *
FROM log_in_attempts
WHERE NOT country LIKE 'mex%';
```

### 5. Reconstruct Chronological Event Timeline (`200 rows`)
Sorted all login events by date and timestamp (earliest record: `bsand` at `2022-05-08 00:19:11`):
```sql
SELECT *
FROM log_in_attempts
ORDER BY login_date, login_time;
```
