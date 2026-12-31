# SQL Security Queries: Relational Table Joins (`INNER JOIN`)

## Objective
Combine endpoint inventory records (`machines`) with personnel directory data (`employees`) using `INNER JOIN` on `device_id` so analysts can map compromised or unpatched machines directly to their assigned owners.

---

## Query Executed (`185 rows returned`)

```sql
SELECT *
FROM machines
INNER JOIN employees ON machines.device_id = employees.device_id;
```

### Best-Practice Column Selection
When joining tables that share a column name (`device_id`), explicitly specifying table-qualified columns avoids duplicate headers in production reporting:
```sql
SELECT
    machines.device_id,
    machines.operating_system,
    machines.OS_patch_date,
    employees.employee_id,
    employees.username,
    employees.department,
    employees.office
FROM machines
INNER JOIN employees ON machines.device_id = employees.device_id;
```
