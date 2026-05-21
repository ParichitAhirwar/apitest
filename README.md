# Bajaj Finserv Health - Qualifier 1 (PYTHON)

This repository contains the solution for Qualifier 1 of the Bajaj Finserv Health / HealthRx campus hiring challenge.

## Challenge Workflow
The Python application automates the following steps:
1. **App Startup:** Sends a POST request to generate a unique webhook and JWT access token.
2. **SQL Problem Solving:** Resolves the assigned SQL query problem (Question 1 assigned based on the odd ending digit `5` of enrollment number `0827CS231175`).
3. **Submission:** Sends the final SQL query in a POST request payload to the returned webhook URL using the retrieved `accessToken` for authorization.

## Assigned SQL Problem Statement (Question 1)
Find the highest salary that was credited to an employee, but only for transactions that were not made on the 1st day of any month. Along with the salary, extract the employee data like combined full name (format: `<first name> <last name>`), age, and department.

### Database Schema
- **DEPARTMENT:** `DEPARTMENT_ID` (Primary Key), `DEPARTMENT_NAME`
- **EMPLOYEE:** `EMP_ID` (Primary Key), `FIRST_NAME`, `LAST_NAME`, `DOB` (Date of Birth), `GENDER`, `DEPARTMENT` (Foreign Key referencing `DEPARTMENT_ID`)
- **PAYMENTS:** `PAYMENT_ID` (Primary Key), `EMP_ID` (Foreign Key referencing `EMP_ID`), `AMOUNT`, `PAYMENT_TIME`

### Final SQL Solution
```sql
SELECT 
    p.AMOUNT AS SALARY,
    CONCAT(e.FIRST_NAME, ' ', e.LAST_NAME) AS NAME,
    TIMESTAMPDIFF(YEAR, e.DOB, CURDATE()) AS AGE,
    d.DEPARTMENT_NAME
FROM PAYMENTS p
JOIN EMPLOYEE e ON p.EMP_ID = e.EMP_ID
JOIN DEPARTMENT d ON e.DEPARTMENT = d.DEPARTMENT_ID
WHERE DAY(p.PAYMENT_TIME) <> 1
ORDER BY p.AMOUNT DESC
LIMIT 1;
```

## How to Run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Execute the Python script:**
   ```bash
   python main.py
   ```
