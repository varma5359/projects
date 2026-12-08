-- Starter SQL for HR workforce analysis.
-- Import employees.csv into a table named employees first.

-- 1. Validate record count and employment status values.
SELECT employment_status, COUNT(*) AS employee_records
FROM employees
GROUP BY employment_status;

-- 2. TODO: Calculate snapshot headcount and active/exited record counts.
-- 3. TODO: Compare exit share by department and job level.
-- 4. TODO: Compare exit share by tenure band.
-- 5. TODO: Explore overtime and satisfaction distributions by status.
-- 6. TODO: Check small groups before reporting any breakdown.

-- Important: this dataset is a snapshot. Do not label exited-record share
-- as an annual attrition rate without a defined period and denominator.
