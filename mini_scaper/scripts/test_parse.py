import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scraper.fetch import fetch
from scraper.parse import parse_listing

URL = "https://books.toscrape.com/catalogue/page-1.html"

if __name__ == "__main__":
    html = fetch(URL)
    books = parse_listing(html, URL)
    print(f"parsed {len(books)} books")
    for book in books[:3]:
        print(book)
