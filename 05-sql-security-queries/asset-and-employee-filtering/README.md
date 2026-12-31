# SQL Security Queries: Asset & Employee Filtering

## Objective
Query the `organization` MariaDB database (`machines` and `employees` tables) to identify workstations requiring OS updates and locate staff across departments and office buildings.

---

## Schema Inspection & Queries

### 1. Inspect Table Structures
```sql
DESCRIBE machines;
DESCRIBE employees;
```

### 2. Retrieve All Organization Machines (`200 rows`)
```sql
SELECT device_id, operating_system
FROM machines;
```

### 3. Identify Machines Running `OS 2` for Patching (`80 rows`)
```sql
SELECT device_id, operating_system
FROM machines
WHERE operating_system = 'OS 2';
```

### 4. Filter Employees by Department & Office Location
```sql
-- Retrieve Finance department staff (first record: employee_id 1003, sgilmore)
SELECT *
FROM employees
WHERE department = 'Finance';

-- Retrieve Sales department staff (33 employees)
SELECT *
FROM employees
WHERE department = 'Sales';

-- Locate the employee assigned to office South-109 (employee_id 1010, jlansky)
SELECT *
FROM employees
WHERE office = 'South-109';

-- List all employees located in the South building using wildcard matching
SELECT *
FROM employees
WHERE office LIKE 'South%';

-- Filter Marketing staff located in the East building (7 rows; first: elarson)
SELECT *
FROM employees
WHERE department = 'Marketing' AND office LIKE 'East%';

-- Retrieve employees in either Finance or Sales (71 rows; first Sales: lrodriqu)
SELECT *
FROM employees
WHERE department = 'Finance' OR department = 'Sales';

-- Exclude Information Technology staff to audit non-IT personnel (161 rows)
SELECT *
FROM employees
WHERE NOT department = 'Information Technology';
```
