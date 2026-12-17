"""Import users (name,email) from a CSV file into SQLite.
Usage: python q3_csv_import.py [users.csv]"""
import csv
import re
import sqlite3
import sys

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def import_users(csv_path, db_path="users.db"):
    inserted, skipped = 0, []
    conn = sqlite3.connect(db_path)
    try:
        conn.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY, name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE)""")
        with open(csv_path, newline="", encoding="utf-8-sig") as f, conn:
            reader = csv.DictReader(f)
            if not {"name", "email"} <= set(reader.fieldnames or []):
                raise ValueError("CSV must have 'name' and 'email' columns")
            for row in reader:
                name = (row["name"] or "").strip()
                email = (row["email"] or "").strip().lower()
                if not name or not EMAIL_RE.match(email):
                    skipped.append((reader.line_num, "invalid data"))
                    continue
                cur = conn.execute(  # parameterised: no SQL injection
                    "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                    (name, email))
                if cur.rowcount:
                    inserted += 1
                else:
                    skipped.append((reader.line_num, "duplicate email"))
    finally:
        conn.close()
    return inserted, skipped

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "users.csv"
    try:
        count, bad = import_users(path)
    except (OSError, ValueError) as exc:
        sys.exit(f"Import failed: {exc}")
    print(f"Inserted {count} users, skipped {len(bad)}")
    for line, reason in bad:
        print(f"  line {line}: {reason}")
