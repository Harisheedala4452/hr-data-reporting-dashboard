import argparse
from pathlib import Path
from .db import load_csv, connect
from . import queries
from .report import render_html

def main(argv=None):
    ap = argparse.ArgumentParser(description="Build HR HTML report from CSV via SQLite")
    ap.add_argument("--csv", default="data/sample_employees.csv")
    ap.add_argument("--db", default="/tmp/hr.db")
    ap.add_argument("--out", default="outputs/report.html")
    args = ap.parse_args(argv)
    count = load_csv(args.csv, args.db)
    conn = connect(args.db)
    try:
        html_text = render_html(queries.summary(conn),
                                queries.headcount_by_department(conn),
                                queries.average_salary_by_department(conn),
                                queries.hires_by_year(conn))
    finally:
        conn.close()
    out = Path(args.out); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html_text, encoding="utf-8")
    print(f"Loaded {count} employees. Report written to {out}")

if __name__ == "__main__":
    main()
