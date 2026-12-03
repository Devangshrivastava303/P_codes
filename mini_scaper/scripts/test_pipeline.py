import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scraper.db import create_run, finish_run, save_observation, upsert_book
from scraper.fetch import fetch
from scraper.parse import parse_listing

URL = "https://books.toscrape.com/catalogue/page-1.html"
CATEGORY = "catalogue"


def store_page(url, category, run_id):
    html = fetch(url)
    books = parse_listing(html, url)
    for book in books:
        upsert_book(book["book_key"], book["title"], category)
        save_observation(
            run_id,
            book["book_key"],
            book["title"],
            category,
            book["price"],
            book["availability"],
            book["rating"],
            book["source_url"],
        )
    return len(books)


if __name__ == "__main__":
    run_id = create_run()
    print("run_id:", run_id)

    count = store_page(URL, CATEGORY, run_id)
    print("stored:", count, "books")

    finish_run(run_id, "done", pages_done=1)
    print("run finished")
