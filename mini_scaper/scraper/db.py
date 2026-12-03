import atexit

from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

from .config import DATABASE_URL,SCHEMA_PATH

pool=ConnectionPool(
    conninfo=DATABASE_URL,
    min_size=1,
    max_size=5,
    open=True,
    kwargs={"row_factory":dict_row},
)
atexit.register(pool.close)

def init_schema():
    sql=SCHEMA_PATH.read_text(encoding="utf-8")
    with pool.connection() as conn:
        conn.execute(sql)

def create_run():
    with pool.connection() as conn:
        return conn.execute("INSERT INTO runs DEFAULT VALUES RETURNING id").fetchone()["id"]

def finish_run(run_id,status="done",pages_done=0,pages_failed=0):
    with pool.connection() as conn:
        conn.execute(
            """ UPDATE runs SET status=%s , finished_at=now(),
                    pages_done=%s, pages_failed=%s WHERE id=%s""",
                    (status,pages_done,pages_failed,run_id)
        )

def claim_job():
    with pool.connection() as conn:
        return conn.execute(
            """
            UPDATE jobs SET status='running', updated_at=now()
            WHERE id = (
                SELECT id FROM jobs
                WHERE status='pending'
                ORDER BY priority DESC, created_at
                FOR UPDATE SKIP LOCKED
                LIMIT 1
            )
            RETURNING *;
            """
        ).fetchone()


def complete_job(job_id):
    with pool.connection() as conn:
        conn.execute("UPDATE jobs SET status='done', updated_at=now() WHERE id=%s", (job_id,))


def fail_job(job_id, error, max_attempts=3):
    with pool.connection() as conn:
        conn.execute(
            """
            UPDATE jobs
            SET attempts = attempts + 1,
                last_error = %s,
                status = CASE WHEN attempts + 1 >= %s THEN 'failed' ELSE 'pending' END,
                updated_at = now()
            WHERE id = %s
            """,
            (error, max_attempts, job_id),
        )


def upsert_book(book_key, title, category):
    with pool.connection() as conn:
        conn.execute(
            """
            INSERT INTO books (book_key, title, category)
            VALUES (%s, %s, %s)
            ON CONFLICT (book_key) DO UPDATE
            SET title = EXCLUDED.title,
                category = EXCLUDED.category,
                last_seen_at = now()
            """,
            (book_key, title, category),
        )


def save_observation(run_id, book_key, title, category, price,
                     availability, rating, source_url,
                     parser_version="v0", currency="GBP"):
    with pool.connection() as conn:
        conn.execute(
            """
            INSERT INTO observations
              (run_id, book_key, title, category, price, currency,
               availability, rating, source_url, parser_version)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            ON CONFLICT (book_key, run_id) DO NOTHING
            """,
            (run_id, book_key, title, category, price, currency,
             availability, rating, source_url, parser_version),
        )


def coverage():
    with pool.connection() as conn:
        return conn.execute(
            "SELECT status, count(*) AS n FROM jobs GROUP BY status ORDER BY status"
        ).fetchall()