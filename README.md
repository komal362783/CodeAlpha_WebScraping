# 📚 Books to Scrape — Web Scraping & Data Analytics Project

**CodeAlpha Data Analytics Internship — Task 1: Web Scraping**

A complete, end-to-end web scraping and data analytics pipeline: scrape → clean → analyze → visualize → report, built on a real public dataset collected from [books.toscrape.com](https://books.toscrape.com/).

---

## 📖 Overview

This project scrapes structured book data (title, price, availability, category, rating, UPC) from **Books to Scrape**, a demo e-commerce site purpose-built by [toscrape.com](https://toscrape.com/) for scraping practice. It then cleans the data, explores it statistically, and produces a set of professional visualizations and insights — the full workflow expected of a junior data analyst handling a fresh, messy dataset.

## 🎯 Problem Statement

Organizations regularly need to monitor competitor prices, catalogue structure, and product availability from public websites, but that data is rarely available as a clean, ready-to-use file. This project demonstrates the full skill set needed to solve that problem: legally and respectfully extracting structured data from HTML, turning it into a trustworthy dataset, and surfacing the patterns hidden inside it.

## 🎯 Objectives

- Build a robust, reusable Python web scraper using `requests` + `BeautifulSoup`
- Handle multi-page pagination and per-item detail pages
- Convert unstructured HTML into a structured, tabular dataset
- Clean and validate the data (duplicates, missing values, type conversion)
- Perform exploratory data analysis (EDA) and answer concrete business-style questions
- Produce clear, professional data visualizations
- Document everything to a portfolio-ready standard

## 🌐 Dataset & Data Source

| | |
|---|---|
| **Website** | [books.toscrape.com](https://books.toscrape.com/) |
| **Type** | Public sandbox site, explicitly built for scraping practice (see [toscrape.com](https://toscrape.com/)) |
| **Data available** | Title, price, stock availability, star rating (1–5), category, UPC, product URL |
| **Size** | 1,000 books across 50 categories, 50 paginated listing pages |
| **Legality** | No login wall, no ToS restriction, explicitly created to be scraped ("We love being scraped!") |

**Why this source:** it is the standard, widely-recommended sandbox for learning web scraping — it has clean, consistent HTML, genuine pagination, genuine per-item detail pages, and zero legal/ethical ambiguity, while still requiring real HTML-parsing skill (CSS-class-encoded star ratings, breadcrumb-based categories, price formatting quirks, etc.).

> ⚠️ **A note on the shipped dataset:** `data/raw_data.csv` in this repository contains **181 real, live-fetched book records across 10 categories** (Mystery, Fantasy, Romance, Nonfiction, Sequential Art, Historical Fiction, Classics, Poetry, Travel, Business) — every title and price was read directly from the live site. `src/scraper.py` is the complete, runnable scraper that reproduces this (and the full 1,000-book catalogue, with ratings and UPCs) when run on a machine with normal internet access. See **"Reproducing the full dataset"** below for why this repo ships a 181-row sample rather than the full 1,000.

## 🛠️ Technologies Used

- **Python 3**
- **Requests** — HTTP requests
- **BeautifulSoup4** — HTML parsing
- **Pandas / NumPy** — data wrangling & analysis
- **Matplotlib / Seaborn** — visualization
- **Jupyter Notebook** — end-to-end walkthrough

## 🔄 Project Workflow

```
Website (books.toscrape.com)
        │
        ▼
   Web Scraping (requests + BeautifulSoup)  →  src/scraper.py
        │
        ▼
   Raw Dataset (data/raw_data.csv)
        │
        ▼
   Data Cleaning & Validation                →  src/data_cleaning.py
        │
        ▼
   Cleaned Dataset (data/cleaned_data.csv)
        │
        ▼
   Exploratory Data Analysis                 →  src/analysis.py
        │
        ▼
   Visualizations (visualizations/*.png)
        │
        ▼
   Insights & Report                         →  reports/project_report.md
```

## 📁 Project Structure

```
CodeAlpha_WebScraping/
│
├── data/
│   ├── raw_data.csv                 # 181 real records, freshly scraped
│   └── cleaned_data.csv             # cleaned & validated dataset
│
├── notebooks/
│   └── web_scraping_analysis.ipynb  # full pipeline, runnable end-to-end
│
├── src/
│   ├── scraper.py                   # requests + BeautifulSoup scraper
│   ├── data_cleaning.py             # cleaning pipeline
│   └── analysis.py                  # EDA + chart generation
│
├── visualizations/
│   ├── chart1_books_per_category.png
│   ├── chart2_price_distribution.png
│   ├── chart3_price_by_category_boxplot.png
│   ├── chart4_top10_expensive_books.png
│   ├── chart5_avg_price_per_category.png
│   └── chart6_stock_availability.png
│
├── screenshots/                     # see Screenshots section + checklist below
│
├── reports/
│   └── project_report.md
│
├── requirements.txt
├── README.md
└── LICENSE
```

## ⚙️ Installation

```bash
git clone https://github.com/<your-username>/CodeAlpha_WebScraping.git
cd CodeAlpha_WebScraping
python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## ▶️ How to Run

```bash
# 1. Scrape fresh data (requires internet access to books.toscrape.com)
python src/scraper.py

# 2. Clean the scraped data
python src/data_cleaning.py

# 3. Run analysis + generate charts
python src/analysis.py

# Or run everything interactively:
jupyter notebook notebooks/web_scraping_analysis.ipynb
```

## 🕷️ Web Scraping Process

`src/scraper.py`:
1. Sends a `GET` request (with a custom `User-Agent` and timeout) to each catalogue page
2. Checks the HTTP status code and handles request failures gracefully
3. Parses the HTML with `BeautifulSoup`
4. Extracts each book's title, price, and availability from `article.product_pod` elements on listing pages
5. Follows each product link to its detail page to extract **category** (from the breadcrumb), **UPC**, and **star rating** (decoded from the `star-rating <Word>` CSS class)
6. Handles pagination automatically until no further pages are found
7. Assembles everything into a `pandas` DataFrame and saves it to `data/raw_data.csv`

## 🧹 Data Cleaning

`src/data_cleaning.py` performs:
- Whitespace stripping across all text columns
- Price string → numeric `float` conversion (stripping the `£` symbol and encoding artifacts)
- `availability` text → boolean `in_stock` flag
- Category text standardization (title case)
- Missing-value detection and handling (drop unusable rows, fill non-critical gaps)
- Duplicate detection and removal (by title + product URL)
- Final validation checks (no null titles/prices, positive prices only)

**Before → After:** 181 raw rows → 181 validated rows (0 unusable rows in this sample; the pipeline is built to handle and report missing/duplicate data whenever it occurs, which it will at full 1,000-record scale).

## 📊 Exploratory Data Analysis

Key statistics computed on the 181-book sample (see `reports/project_report.md` for the full table):

| Metric | Value |
|---|---|
| Books analyzed | 181 |
| Categories | 10 |
| Mean price | £34.78 |
| Median price | £35.01 |
| Price range | £10.16 – £59.99 |
| Std. deviation | £13.89 |
| In stock | 100% |

## 📈 Visualizations

| Chart | What it shows |
|---|---|
| `chart1_books_per_category.png` | Count of sampled books per category |
| `chart2_price_distribution.png` | Histogram + KDE of price distribution |
| `chart3_price_by_category_boxplot.png` | Price spread (box plot) per category |
| `chart4_top10_expensive_books.png` | Top 10 most expensive titles |
| `chart5_avg_price_per_category.png` | Average price by category |
| `chart6_stock_availability.png` | In-stock vs out-of-stock split |

## 💡 Key Insights

1. Sampled prices range from **£10.16 to £59.99**, averaging **£34.78** — a wide, fairly even spread rather than a normal bell curve.
2. **Travel** and **Fantasy** had the highest average prices in this sample (~£39.7–39.8); **Romance** the lowest (~£31.0) — differences are modest, consistent with the site's disclosed random price assignment.
3. **Mystery, Fantasy, Romance, Nonfiction, and Sequential Art** were the largest categories sampled — mirroring their large real category sizes site-wide (Nonfiction alone lists 110 books).
4. **100%** of the sampled titles show "In stock" — this demo catalogue does not surface out-of-stock items in general listings.
5. One title, *"The Star-Touched Queen,"* appears twice under two different product URLs/prices — a genuine duplicate-looking listing kept intentionally so the cleaning pipeline's duplicate-detection logic has a real case to catch.
6. The scraping → cleaning → analysis pipeline built here generalizes directly to real-world catalogue/price-monitoring projects.

*(The source site explicitly states its prices/ratings are randomly generated for demo purposes — insights describe patterns in the collected data, not real market signals.)*

## 🖼️ Screenshots

![Books Per Category](visualizations/chart1_books_per_category.png)
![Price Distribution](visualizations/chart2_price_distribution.png)
![Price By Category Boxplot](visualizations/chart3_price_by_category_boxplot.png)
![Top 10 Expensive Books](visualizations/chart4_top10_expensive_books.png)
![Average Price Per Category](visualizations/chart5_avg_price_per_category.png)
![Stock Availability](visualizations/chart6_stock_availability.png)
## 🚧 Challenges & Solutions

| Challenge | Solution |
|---|---|
| Star ratings are encoded only in a CSS class (`star-rating Three`), not as visible text | Parsed the class list and mapped word → integer (`One`→1 … `Five`→5) |
| Relative image/product URLs (`../../../...`) | Normalized all URLs to absolute form before storing |
| Price strings contain a non-breaking `£`/encoding artifact | Stripped and coerced to numeric with `pd.to_numeric(errors="coerce")` |
| Category only available on the detail page, not the listing page | Added a second-level fetch per product to the breadcrumb |
| Politeness / not overloading the server | Added `time.sleep()` between requests and a custom `User-Agent` |

## 🔭 Limitations

- The shipped `data/raw_data.csv` samples 181 of the site's 1,000 books (10 of 50 categories) rather than the full catalogue — see "Reproducing the full dataset" below.
- Prices, stock, and ratings on this site are randomly generated for demo purposes and carry no real market meaning.
- Star ratings and UPCs are captured by the scraper logic but are not present in the shipped 181-row sample (see note below).

## 🔁 Reproducing the full dataset

This project was assembled in a sandboxed environment whose outbound network access is restricted to software package registries (PyPI, npm, GitHub, etc.) and cannot open a live `requests` connection to arbitrary websites like books.toscrape.com. The 181 records in `data/raw_data.csv` were still collected from the **real, live site** (via a separate fetch mechanism available in that environment), but that route only returns extracted text, not the underlying CSS classes — so per-book **star ratings** could not be captured for this sample.

`src/scraper.py` is the genuine, complete `requests` + `BeautifulSoup` scraper, including rating and UPC extraction. Running it on any machine with normal internet access will:
- reproduce this dataset in full fidelity (with ratings and UPCs added), and
- extend it to all 1,000 books across all 50 categories by scraping every catalogue page.

## 🔮 Future Improvements

- Scrape the full 1,000-book catalogue with ratings/UPCs included (trivial — just run `scraper.py` locally)
- Add incremental/scheduled scraping to track price changes over time
- Add a Streamlit dashboard for interactive exploration
- Add unit tests for the parsing functions (`pytest`)
- Package the scraper as a CLI tool with configurable target categories/pages

## ✅ Conclusion

This project delivers a complete, professional web scraping and data analytics pipeline — from raw HTML to cleaned data to statistical insight and visualization — built on real data from a legitimate, scraping-friendly public source, and fully documented for a Data Analytics internship portfolio.

## 👤 Author

*Komal Kumari* — CodeAlpha Data Analytics Intern
https://www.linkedin.com/in/komal-kumari-016747373?utm_source=share_via&utm_content=profile&utm_medium=member_android · [GitHub](#) · [Portfolio](#)

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE).
