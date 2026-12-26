import tempfile, unittest
from pathlib import Path
from hr_dashboard.db import load_csv, connect
from hr_dashboard import queries
from hr_dashboard.report import render_html

CSV = """employee_id,department,role,hire_date,salary,status,location
E1,IT,Admin,2022-01-01,80000,active,Lubbock
E2,IT,Tech,2023-01-01,60000,left,Lubbock
E3,HR,Recruiter,2023-06-01,50000,active,Remote
"""

class DashboardTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name)
        self.csv = d / "e.csv"; self.csv.write_text(CSV)
        self.db = d / "hr.db"
        self.assertEqual(load_csv(self.csv, self.db), 3)
        self.conn = connect(self.db)
    def tearDown(self):
        self.conn.close(); self.tmp.cleanup()
    def test_summary(self):
        s = queries.summary(self.conn)
        self.assertEqual((s["total"], s["active"], s["departed"]), (3, 2, 1))
    def test_headcount(self):
        rows = {r["department"]: r for r in queries.headcount_by_department(self.conn)}
        self.assertEqual(rows["IT"]["active"], 1)
        self.assertEqual(rows["HR"]["total"], 1)
    def test_avg_salary_active_only(self):
        rows = {r["department"]: r["avg_salary"] for r in queries.average_salary_by_department(self.conn)}
        self.assertEqual(rows["IT"], 80000.0)
    def test_report_html(self):
        out = render_html(queries.summary(self.conn), queries.headcount_by_department(self.conn),
                          queries.average_salary_by_department(self.conn), queries.hires_by_year(self.conn))
        self.assertIn("HR Data Report", out); self.assertIn("<svg", out)

if __name__ == "__main__":
    unittest.main()
