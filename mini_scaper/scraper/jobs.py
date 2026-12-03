from .db import pool


def enqueue_job(site, category, page_url, priority=0, source="manual"):
    with pool.connection() as conn:
        row = conn.execute(
            """
            INSERT INTO jobs (site, category, page_url, priority, source)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT DO NOTHING
            RETURNING id
            """,
            (site, category, page_url, priority, source),
        ).fetchone()
        return row["id"] if row else None
