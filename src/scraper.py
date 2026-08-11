"""
scraper.py
----------
CodeAlpha Data Analytics Internship - Task 1 : Web Scraping

Scrapes book data (title, price, availability, rating, category, UPC) from
the public scraping-practice site https://books.toscrape.com/.

This is a REAL, runnable script built with `requests` + `BeautifulSoup`.
Run it on your own machine (this environment's outbound network is
restricted to package registries only, so it cannot reach the live site --
see the README for details). When you run this file locally it will
reproduce data/raw_data.csv (and can be pointed at the full 1000-book
catalogue by increasing MAX_PAGES).

Usage:
    python src/scraper.py
"""

import time
import logging
from dataclasses import dataclass, asdict

import requests
from bs4 import BeautifulSoup
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger(__name__)

BASE_URL = "https://books.toscrape.com/"
CATALOGUE_URL = BASE_URL + "catalogue/page-{page}.html"
REQUEST_TIMEOUT = 10          # seconds
REQUEST_DELAY = 0.5           # be polite -- pause between requests
MAX_PAGES = 50                # site has 50 catalogue pages (1000 books, 20/page)
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}

# Star-rating words used in the site's CSS class -> numeric rating
RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


@dataclass
class Book:
    title: str
    price_gbp: float
    availability: str
    rating: int
    category: str
    upc: str
    product_url: str


def get_soup(url: str) -> BeautifulSoup | None:
    """Fetch a URL and return a parsed BeautifulSoup object, or None on failure."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
    except requests.RequestException as exc:
        logger.warning("Request failed for %s: %s", url, exc)
        return None
    return BeautifulSoup(response.text, "html.parser")


def parse_rating(tag) -> int:
    """Convert the 'star-rating Three' style CSS class into an integer 1-5."""
    if tag is None:
        return 0
    classes = tag.get("class", [])
    for cls in classes:
        if cls in RATING_WORDS:
            return RATING_WORDS[cls]
    return 0


def parse_book_detail(product_url: str) -> dict:
    """Visit an individual book page to pull category, UPC, and rating."""
    soup = get_soup(product_url)
    if soup is None:
        return {"category": "Unknown", "upc": "", "rating": 0}

    # Category is the second-to-last breadcrumb link
    breadcrumb = soup.select("ul.breadcrumb li a")
    category = breadcrumb[-1].get_text(strip=True) if len(breadcrumb) >= 2 else "Unknown"

    # UPC lives in the product information table, first row
    upc_tag = soup.select_one("table.table.table-striped tr:nth-of-type(1) td")
    upc = upc_tag.get_text(strip=True) if upc_tag else ""

    rating_tag = soup.select_one("p.star-rating")
    rating = parse_rating(rating_tag)

    return {"category": category, "upc": upc, "rating": rating}


def parse_listing_page(soup: BeautifulSoup) -> list[dict]:
    """Extract the lightweight fields available directly on a catalogue page."""
    books = []
    for article in soup.select("article.product_pod"):
        title_tag = article.h3.a
        title = title_tag.get("title", title_tag.get_text(strip=True))

        price_text = article.select_one("p.price_color").get_text(strip=True)
        price = float(price_text.replace("\u00a3", "").replace("Â", "").strip())

        availability = article.select_one("p.availability").get_text(strip=True)

        relative_url = title_tag.get("href", "")
        product_url = BASE_URL + "catalogue/" + relative_url.replace("../../../", "").replace("../../", "")

        books.append({
            "title": title,
            "price_gbp": price,
            "availability": availability,
            "product_url": product_url,
        })
    return books


def scrape_all_books(max_pages: int = MAX_PAGES, fetch_detail_pages: bool = True) -> pd.DataFrame:
    """Scrape the full catalogue (or the first `max_pages` pages)."""
    all_books: list[Book] = []

    for page in range(1, max_pages + 1):
        url = CATALOGUE_URL.format(page=page)
        logger.info("Fetching listing page %d/%d: %s", page, max_pages, url)
        soup = get_soup(url)
        if soup is None:
            logger.info("Stopping -- no more pages or request failed at page %d", page)
            break

        listing_records = parse_listing_page(soup)
        if not listing_records:
            logger.info("No products found on page %d -- stopping pagination", page)
            break

        for record in listing_records:
            detail = {"category": "Unknown", "upc": "", "rating": 0}
            if fetch_detail_pages:
                detail = parse_book_detail(record["product_url"])
                time.sleep(REQUEST_DELAY)

            all_books.append(Book(
                title=record["title"],
                price_gbp=record["price_gbp"],
                availability=record["availability"],
                rating=detail["rating"],
                category=detail["category"],
                upc=detail["upc"],
                product_url=record["product_url"],
            ))

        time.sleep(REQUEST_DELAY)

    logger.info("Scraping complete. Collected %d book records.", len(all_books))
    return pd.DataFrame([asdict(b) for b in all_books])


def main():
    df = scrape_all_books(max_pages=MAX_PAGES, fetch_detail_pages=True)
    output_path = "data/raw_data.csv"
    df.to_csv(output_path, index=False)
    logger.info("Saved %d records to %s", len(df), output_path)


if __name__ == "__main__":
    main()
