import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import requests

from scraper.fetch import fetch
from scraper.jobs import enqueue_job
from scraper.parse import parse_next_url

START_URL = "https://books.toscrape.com/catalogue/page-1.html"
SITE = "books.toscrape.com"
CATEGORY = "catalogue"


def enumerate_pages(session):
    page = START_URL
    urls = []
    while page and len(urls) < 60:
        urls.append(page)
        html = fetch(page, session=session)
        page = parse_next_url(html, page)
    return urls


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    session = requests.Session()
    urls = enumerate_pages(session)
    enqueued = sum(
        1 for url in urls if enqueue_job(SITE, CATEGORY, url, source="pagination")
    )
    print(f"pages: {len(urls)}, newly enqueued: {enqueued}")
