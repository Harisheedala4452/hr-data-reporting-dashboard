# HR Data Reporting Dashboard

A small, dependency-free Python project that loads synthetic HR employee data
from CSV into SQLite, runs SQL reporting queries, and generates a standalone
HTML report with an inline SVG chart.

> Sample data in `data/sample_employees.csv` is synthetic and created for
> learning/demo purposes. It is not real employee data.

## Features
- CSV -> SQLite loader with a defined schema
- SQL queries: headcount by department, average salary by department,
  active vs. departed counts, hires by year
- HTML report generation (no external libraries or network needed)
- Command-line interface
- Unit tests using Python's built-in `unittest`

## Run
```bash
python3 -m hr_dashboard --csv data/sample_employees.csv --db /tmp/hr.db --out outputs/report.html
```
Open `outputs/report.html` in a browser.

## Test
```bash
python3 -m unittest discover -s tests -v
```

## Skills demonstrated
Python, SQLite, SQL aggregation (`GROUP BY`, `AVG`, `COUNT`, `CASE`),
CSV parsing, HTML/SVG report generation, CLI design, unit testing.

## Status (Dec 28, 2026)
Local demo project with synthetic data; not deployed anywhere. Unit tests verified locally Dec 28, 2026: 4/4 pass (`python3 -m unittest discover -s tests -v`). GitHub Actions CI workflow (`.github/workflows/ci.yml`) added Dec 28; first GitHub run pending push.
