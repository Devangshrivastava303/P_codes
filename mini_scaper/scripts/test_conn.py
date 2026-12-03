import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scraper.db import pool, create_run, claim_job, complete_job, coverage, finish_run

with pool.connection() as conn:
    print("server:", conn.execute("SHOW server_version").fetchone()["server_version"])
    print("db:", conn.execute("SELECT current_database() AS db").fetchone()["db"])

run_id = create_run()
print("run_id:", run_id)

with pool.connection() as conn:
    for url in ("https://example.com/page/1", "https://example.com/page/2"):
        conn.execute(
            "INSERT INTO jobs (site, category, page_url) VALUES (%s,%s,%s) ON CONFLICT DO NOTHING",
            ("books.toscrape.com", "Test", url),
        )

j1 = claim_job()
j2 = claim_job()
print("claimed:", j1["id"], j2["id"])
assert j1["id"] != j2["id"], "both workers claimed the same job!"
complete_job(j1["id"])
complete_job(j2["id"])
finish_run(run_id, "done", pages_done=2)
print("coverage:", coverage())