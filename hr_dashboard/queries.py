"""SQL reporting queries over the employees table."""

def headcount_by_department(conn):
    return [dict(r) for r in conn.execute("""
        SELECT department,
               COUNT(*) AS total,
               SUM(CASE WHEN status='active' THEN 1 ELSE 0 END) AS active,
               SUM(CASE WHEN status='left' THEN 1 ELSE 0 END) AS departed
        FROM employees GROUP BY department ORDER BY department""")]

def average_salary_by_department(conn):
    return [dict(r) for r in conn.execute("""
        SELECT department, ROUND(AVG(salary),2) AS avg_salary, COUNT(*) AS employees
        FROM employees WHERE status='active'
        GROUP BY department ORDER BY avg_salary DESC""")]

def hires_by_year(conn):
    return [dict(r) for r in conn.execute("""
        SELECT substr(hire_date,1,4) AS hire_year, COUNT(*) AS hires
        FROM employees GROUP BY hire_year ORDER BY hire_year""")]

def summary(conn):
    row = conn.execute("""
        SELECT COUNT(*) AS total,
               SUM(CASE WHEN status='active' THEN 1 ELSE 0 END) AS active,
               SUM(CASE WHEN status='left' THEN 1 ELSE 0 END) AS departed,
               ROUND(AVG(salary),2) AS avg_salary
        FROM employees""").fetchone()
    return dict(row)
