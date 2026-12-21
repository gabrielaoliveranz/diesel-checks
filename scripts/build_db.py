"""Creates data/diesel_checks.db from sql/00_schema.sql and the CSV files in data/,
then runs every check in sql/ and prints the result. Needs only Python 3."""
import csv, sqlite3, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
db_path = root / "data" / "diesel_checks.db"
if db_path.exists(): db_path.unlink()
db = sqlite3.connect(db_path)
db.executescript((root / "sql/00_schema.sql").read_text())
for table in ["dim_month", "dim_site", "dim_port", "fact_traffic_month", "fact_diesel_month", "fact_trade_port_month"]:
    with open(root / f"data/{table}.csv", newline="", encoding="utf-8") as f:
        r = csv.reader(f); cols = next(r)
        db.executemany(f"INSERT INTO {table} ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})", r)
db.commit()
for sql in sorted((root / "sql").glob("0[1-9]_*.sql")):
    print(f"\n== {sql.name}")
    for stmt in [s for s in sql.read_text().split(";") if s.strip()]:
        cur = db.execute(stmt)
        rows = cur.fetchall()
        head = [c[0] for c in cur.description] if cur.description else []
        print("  " + " | ".join(head)); print(f"  ({len(rows)} rows)")
        for row in rows[:5]: print("  ", row)
