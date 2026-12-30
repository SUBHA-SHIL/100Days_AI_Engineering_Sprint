-- 1. Retrieve all employees
SELECT *
FROM employees;

-- 2. Retrieve employees with salary greater than 40,000
SELECT *
FROM employees
WHERE salary > 40000;

-- 3. Sort employees by salary in descending order
SELECT *
FROM employees
ORDER BY salary DESC;

-- 4. Calculate average salary by department
SELECT department_id, AVG(salary) AS average_salary
FROM employees
GROUP BY department_id;

-- 5. Retrieve departments with average salary greater than 45,000 using HAVING
SELECT department_id, AVG(salary) AS average_salary
FROM employees
GROUP BY department_id
HAVING AVG(salary) > 45000;

-- 6. Join employees with a departments table
SELECT 
    e.employee_id,
    e.name AS employee_name,
    e.salary,
    d.department_name
FROM employees e
INNER JOIN departments d 
    ON e.department_id = d.department_id;
