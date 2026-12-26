import csv, sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS employees (
    employee_id TEXT PRIMARY KEY,
    department TEXT NOT NULL,
    role TEXT NOT NULL,
    hire_date TEXT NOT NULL,
    salary INTEGER NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('active','left')),
    location TEXT NOT NULL
);
"""

def load_csv(csv_path, db_path):
    """Load employee CSV into SQLite, replacing existing rows. Returns row count."""
    conn = sqlite3.connect(db_path)
    try:
        conn.execute("DROP TABLE IF EXISTS employees")
        conn.execute(SCHEMA)
        with open(csv_path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        conn.executemany(
            "INSERT INTO employees VALUES (:employee_id,:department,:role,:hire_date,:salary,:status,:location)",
            [{**r, "salary": int(r["salary"])} for r in rows],
        )
        conn.commit()
        return len(rows)
    finally:
        conn.close()

def connect(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn
