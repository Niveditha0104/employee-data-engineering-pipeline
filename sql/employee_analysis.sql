
-- 1. Display all employees
SELECT *
FROM employees;


-- 2. Count total employees
SELECT COUNT(*) AS total_employees
FROM employees;


-- 3. Calculate average salary
SELECT AVG(Salary) AS average_salary
FROM employees;


-- 4. Find the highest-paid employee
SELECT *
FROM employees
WHERE Salary = (
    SELECT MAX(Salary)
    FROM employees
);


-- 5. Display employees in descending salary order
SELECT ID, Name, Salary
FROM employees
ORDER BY Salary DESC;
-- 6. Count employees in each salary range
SELECT
    CASE
        WHEN Salary < 20000 THEN 'Below 20K'
        WHEN Salary BETWEEN 20000 AND 39999 THEN '20K-39K'
        ELSE '40K and above'
    END AS salary_range,
    COUNT(*) AS employee_count
FROM employees
GROUP BY salary_range
ORDER BY employee_count DESC;
-- 7. Find salary ranges with average salary above 30000
SELECT
    CASE
        WHEN Salary < 20000 THEN 'Below 20K'
        WHEN Salary BETWEEN 20000 AND 39999 THEN '20K-39K'
        ELSE '40K and above'
    END AS salary_range,
    AVG(Salary) AS average_salary
FROM employees
GROUP BY salary_range
HAVING AVG(Salary) > 30000;
SELECT
    ID, Name, Salary,
    CASE
        WHEN Salary = 0 THEN 'Not Available'
        WHEN Salary < 30000 THEN 'Low'
        WHEN Salary <= 40000 THEN 'Medium'
        ELSE 'High'
    END AS salary_category
FROM employees;
SELECT *
FROM employees
WHERE Salary > (
    SELECT AVG(Salary)
    FROM employees
);
SELECT MAX(Salary) AS second_highest_salary
FROM employees
WHERE Salary < (
    SELECT MAX(Salary)
    FROM employees
);
WITH salary_summary AS (
    SELECT AVG(Salary) AS avg_salary
    FROM employees
)
SELECT e.*
FROM employees e
CROSS JOIN salary_summary s
WHERE e.Salary > s.avg_salary;
SELECT
    ID,
    Name,
    Salary,
    DENSE_RANK() OVER (ORDER BY Salary DESC) AS salary_rank
FROM employees;
SELECT
    ID,
    Name,
    Salary,
    ROW_NUMBER() OVER (ORDER BY Salary DESC) AS row_num
FROM employees;
SELECT
    ID,
    Name,
    Salary,
    LAG(Salary) OVER (ORDER BY Salary DESC) AS previous_salary
FROM employees;
SELECT
    COUNT(*) AS total_employees,
    MIN(Salary) AS minimum_salary,
    MAX(Salary) AS maximum_salary,
    ROUND(AVG(Salary), 2) AS average_salary,
    SUM(Salary) AS total_salary
FROM employees;