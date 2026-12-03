import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import requests

from scraper.fetch import fetch
from scraper.parse import parse_categories, parse_next_url

URL = "https://books.toscrape.com/catalogue/page-1.html"
CATALOGUE = "https://books.toscrape.com/catalogue/"

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    session = requests.Session()

    html = fetch(URL, session=session)
    categories = parse_categories(html, CATALOGUE)
    print("categories found:", len(categories))
    for category in categories[:3]:
        print("  ", category)

    pages = 1
    page = parse_next_url(html, URL)
    while page and pages < 60:
        html = fetch(page, session=session)
        pages += 1
        page = parse_next_url(html, page)

    print("pages walked:", pages)
    print("last next link:", page)
