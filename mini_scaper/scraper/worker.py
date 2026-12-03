import logging

from .db import claim_job, complete_job, fail_job, save_observation, upsert_book
from .fetch import fetch
from .parse import parse_listing

logger = logging.getLogger(__name__)


def process_one(run_id):
    job = claim_job()
    if not job:
        return None
    try:
        html = fetch(job["page_url"])
        books = parse_listing(html, job["page_url"])
        for book in books:
            upsert_book(book["book_key"], book["title"], job["category"])
            save_observation(
                run_id,
                book["book_key"],
                book["title"],
                job["category"],
                book["price"],
                book["availability"],
                book["rating"],
                book["source_url"],
            )
        complete_job(job["id"])
        logger.info("job %s done (%s books)", job["id"], len(books))
        return "done"
    except Exception as exc:
        logger.exception("job %s failed", job["id"])
        fail_job(job["id"], str(exc))
        return "failed"
