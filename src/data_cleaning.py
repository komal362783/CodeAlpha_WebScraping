"""
data_cleaning.py
-----------------
CodeAlpha Data Analytics Internship - Task 1 : Web Scraping

Cleans data/raw_data.csv and writes data/cleaned_data.csv.

Cleaning steps performed:
    1. Strip stray whitespace from text columns
    2. Standardise text casing / punctuation
    3. Convert price to a proper numeric (float) column
    4. Simplify "availability" into a boolean in_stock flag
    5. Remove exact duplicate records
    6. Handle missing values (report + drop/flag as appropriate)
    7. Validate the final dataset (types, ranges, non-null keys)

Usage:
    python src/data_cleaning.py
"""

import logging
import pandas as pd
import numpy as np

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger(__name__)

RAW_PATH = "data/raw_data.csv"
CLEAN_PATH = "data/cleaned_data.csv"


def load_raw(path: str = RAW_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    logger.info("Loaded raw data: %d rows, %d columns", *df.shape)
    return df


def strip_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    text_cols = df.select_dtypes(include=["object", "string"]).columns
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()
    return df


def standardize_text(df: pd.DataFrame) -> pd.DataFrame:
    # Title case categories for consistent grouping / plotting
    if "category" in df.columns:
        df["category"] = df["category"].str.title()
    return df


def clean_price(df: pd.DataFrame) -> pd.DataFrame:
    if df["price_gbp"].dtype == object:
        df["price_gbp"] = (
            df["price_gbp"].astype(str)
            .str.replace("£", "", regex=False)
            .str.replace("Â", "", regex=False)
            .str.strip()
        )
    df["price_gbp"] = pd.to_numeric(df["price_gbp"], errors="coerce")
    return df


def clean_availability(df: pd.DataFrame) -> pd.DataFrame:
    df["in_stock"] = df["availability"].str.contains("In stock", case=False, na=False)
    return df


def report_missing(df: pd.DataFrame) -> pd.Series:
    missing = df.isna().sum()
    logger.info("Missing values per column:\n%s", missing[missing > 0].to_string() or "None")
    return missing


def report_duplicates(df: pd.DataFrame) -> int:
    dup_count = df.duplicated(subset=["title", "product_url"]).sum()
    logger.info("Duplicate records found (by title + url): %d", dup_count)
    return dup_count


def drop_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    df = df.drop_duplicates(subset=["title", "product_url"]).reset_index(drop=True)
    logger.info("Dropped %d duplicate rows", before - len(df))
    return df


def handle_missing(df: pd.DataFrame) -> pd.DataFrame:
    # Rows missing a title or price are not usable -- drop them
    before = len(df)
    df = df.dropna(subset=["title", "price_gbp"])
    logger.info("Dropped %d rows missing title/price", before - len(df))

    # A missing category is filled with 'Unknown' rather than dropped,
    # since every other field is still usable
    if "category" in df.columns:
        df["category"] = df["category"].fillna("Unknown")

    return df


def validate(df: pd.DataFrame) -> None:
    assert df["price_gbp"].min() > 0, "Found non-positive price -- check cleaning logic"
    assert df["title"].isna().sum() == 0, "Found null titles after cleaning"
    assert df["price_gbp"].isna().sum() == 0, "Found null prices after cleaning"
    logger.info("Validation passed: %d clean rows, price range £%.2f - £%.2f",
                len(df), df["price_gbp"].min(), df["price_gbp"].max())


def clean_pipeline(raw_path: str = RAW_PATH, clean_path: str = CLEAN_PATH) -> pd.DataFrame:
    df = load_raw(raw_path)

    logger.info("--- BEFORE CLEANING ---")
    print(df.head(5))
    print(df.info())

    df = strip_whitespace(df)
    df = clean_price(df)
    df = clean_availability(df)
    df = standardize_text(df)

    report_missing(df)
    report_duplicates(df)

    df = handle_missing(df)
    df = drop_duplicates(df)

    validate(df)

    logger.info("--- AFTER CLEANING ---")
    print(df.head(5))
    print(df.info())

    df.to_csv(clean_path, index=False)
    logger.info("Saved cleaned dataset to %s (%d rows)", clean_path, len(df))
    return df


if __name__ == "__main__":
    clean_pipeline()
