# SQL and Normalization Lessons

These notes cover the database material from the attachment after the MySQL setup section. They are instructional examples only; no database installation or commands are run by this project.

## SQL command groups

- **DDL** defines database structure: `CREATE`, `ALTER`, `RENAME`, `TRUNCATE`, and `DROP`.
- **DML** changes records: `INSERT`, `UPDATE`, and `DELETE`.
- **DQL** retrieves records, commonly using `SELECT`.
- **DCL** manages permissions, and **TCL** manages transactions.

## Example schema and records

```sql
CREATE DATABASE company_db;
USE company_db;

CREATE TABLE employees (
    emp_id INT PRIMARY KEY AUTO_INCREMENT,
    emp_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    department VARCHAR(50),
    salary DECIMAL(10, 2),
    joining_date DATE
);

INSERT INTO employees (emp_name, email, department, salary, joining_date)
VALUES ('Rahul', 'rahul@example.com', 'IT', 50000, '2026-01-10');

SELECT emp_id, emp_name, department, salary FROM employees;

UPDATE employees SET salary = 60000 WHERE emp_id = 1;
DELETE FROM employees WHERE emp_id = 1;
```

Always check the `WHERE` condition before running `UPDATE` or `DELETE`. Without it, every row can be changed or removed. `DROP TABLE`, `DROP DATABASE`, and `TRUNCATE` are destructive; do not run them against data you need.

## Normalization

Normalization reduces duplicated facts and insertion, update, and deletion anomalies.

- **1NF:** each cell contains one atomic value; rows are distinguishable.
- **2NF:** in 1NF, with each non-key attribute fully dependent on the whole candidate key. For a `(student_id, course_id)` key, student names belong in `students`, course names in `courses`, and marks in `enrollments`.
- **3NF:** in 2NF, with no transitive dependency of non-key attributes on a key through another non-key attribute. Store department name/location in `departments`, and reference it by `dept_id` from `employees`.
- **BCNF:** every determinant is a superkey.

A normalized student/course design uses `students(student_id, student_name)`, `courses(course_id, course_name)`, and `enrollments(student_id, course_id, marks)`. An employee/department design uses `employees(emp_id, emp_name, dept_id)` and `departments(dept_id, dept_name, dept_location)`. Join related tables when a report needs the combined view.

## Related application

The working FastAPI + SQLAlchemy + MySQL CRUD example and Alembic migrations are in [`../mysql_employee_api/README.md`](../mysql_employee_api/README.md).
