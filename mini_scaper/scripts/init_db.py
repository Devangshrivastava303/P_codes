import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scraper.db import init_schema, pool

if __name__ == "__main__":
    init_schema()
    print("Schema applied (idempotent).")
    with pool.connection() as conn:
        rows = conn.execute(
            "SELECT tablename FROM pg_tables WHERE schemaname='public' ORDER BY tablename"
        ).fetchall()
    print("Tables:", [r["tablename"] for r in rows])