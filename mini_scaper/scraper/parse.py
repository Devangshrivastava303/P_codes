import re
from decimal import Decimal
from urllib.parse import urljoin

from bs4 import BeautifulSoup

RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def parse_price(text):
    return Decimal(re.sub(r"[^0-9.]", "", text))


def parse_listing(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    books = []
    for article in soup.select("article.product_pod"):
        link = article.select_one("h3 a")
        title = (link.get("title") or link.get_text(strip=True)).strip()
        url = urljoin(base_url, link["href"])
        price = parse_price(article.select_one("p.price_color").get_text(strip=True))
        availability = article.select_one("p.instock.availability").get_text(" ", strip=True)
        classes = article.select_one("p.star-rating").get("class", [])
        rating = next((RATING_WORDS[c] for c in classes if c in RATING_WORDS), None)
        books.append(
            {
                "book_key": url,
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating,
                "source_url": url,
            }
        )
    return books


def parse_next_url(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    link = soup.select_one("li.next a")
    if not link:
        return None
    return urljoin(base_url, link["href"])


def parse_categories(html, catalogue_root):
    soup = BeautifulSoup(html, "html.parser")
    urls = []
    for link in soup.select("div.side_categories ul li a"):
        href = link.get("href")
        if not href or href.endswith("books_1/index.html"):
            continue
        urls.append(urljoin(catalogue_root, href))
    return urls
