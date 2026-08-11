"""
analysis.py
-----------
CodeAlpha Data Analytics Internship - Task 1 : Web Scraping

Performs exploratory data analysis on data/cleaned_data.csv and saves
6 professional visualizations into visualizations/.

Usage:
    python src/analysis.py
"""

import logging
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger(__name__)

CLEAN_PATH = "data/cleaned_data.csv"
VIZ_DIR = "visualizations"

sns.set_theme(style="whitegrid")
plt.rcParams.update({
    "figure.figsize": (10, 6),
    "axes.titlesize": 15,
    "axes.titleweight": "bold",
    "axes.labelsize": 12,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 10,
})


def load_clean(path: str = CLEAN_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    logger.info("Loaded cleaned data: %d rows, %d columns", *df.shape)
    return df


def summary_statistics(df: pd.DataFrame) -> dict:
    stats = {
        "count": len(df),
        "num_categories": df["category"].nunique(),
        "mean_price": df["price_gbp"].mean(),
        "median_price": df["price_gbp"].median(),
        "min_price": df["price_gbp"].min(),
        "max_price": df["price_gbp"].max(),
        "std_price": df["price_gbp"].std(),
        "pct_in_stock": df["in_stock"].mean() * 100,
    }
    logger.info("Summary statistics: %s", stats)
    return stats


def chart_books_per_category(df: pd.DataFrame):
    counts = df["category"].value_counts()
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(x=counts.values, y=counts.index, hue=counts.index, palette="viridis",
                legend=False, ax=ax)
    ax.set_title("Number of Books Sampled per Category")
    ax.set_xlabel("Number of Books")
    ax.set_ylabel("Category")
    for i, v in enumerate(counts.values):
        ax.text(v + 0.3, i, str(v), va="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(f"{VIZ_DIR}/chart1_books_per_category.png", dpi=150)
    plt.close(fig)


def chart_price_distribution(df: pd.DataFrame):
    fig, ax = plt.subplots()
    sns.histplot(df["price_gbp"], bins=20, kde=True, color="#4C72B0", ax=ax)
    ax.axvline(df["price_gbp"].mean(), color="red", linestyle="--", label=f"Mean = £{df['price_gbp'].mean():.2f}")
    ax.axvline(df["price_gbp"].median(), color="green", linestyle="--", label=f"Median = £{df['price_gbp'].median():.2f}")
    ax.set_title("Distribution of Book Prices")
    ax.set_xlabel("Price (£)")
    ax.set_ylabel("Number of Books")
    ax.legend()
    fig.tight_layout()
    fig.savefig(f"{VIZ_DIR}/chart2_price_distribution.png", dpi=150)
    plt.close(fig)


def chart_price_by_category_boxplot(df: pd.DataFrame):
    order = df.groupby("category")["price_gbp"].median().sort_values(ascending=False).index
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.boxplot(data=df, x="category", y="price_gbp", order=order, hue="category",
                palette="Set2", legend=False, ax=ax)
    ax.set_title("Price Spread by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Price (£)")
    ax.tick_params(axis="x", rotation=40)
    fig.tight_layout()
    fig.savefig(f"{VIZ_DIR}/chart3_price_by_category_boxplot.png", dpi=150)
    plt.close(fig)


def chart_top_n_expensive(df: pd.DataFrame, n: int = 10):
    top = df.nlargest(n, "price_gbp")[["title", "price_gbp"]]
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(data=top, x="price_gbp", y="title", hue="title", palette="rocket",
                legend=False, ax=ax)
    ax.set_title(f"Top {n} Most Expensive Books")
    ax.set_xlabel("Price (£)")
    ax.set_ylabel("")
    fig.tight_layout()
    fig.savefig(f"{VIZ_DIR}/chart4_top10_expensive_books.png", dpi=150)
    plt.close(fig)


def chart_avg_price_per_category(df: pd.DataFrame):
    avg = df.groupby("category")["price_gbp"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(x=avg.values, y=avg.index, hue=avg.index, palette="mako",
                legend=False, ax=ax)
    ax.set_title("Average Book Price by Category")
    ax.set_xlabel("Average Price (£)")
    ax.set_ylabel("Category")
    for i, v in enumerate(avg.values):
        ax.text(v + 0.3, i, f"£{v:.2f}", va="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(f"{VIZ_DIR}/chart5_avg_price_per_category.png", dpi=150)
    plt.close(fig)


def chart_stock_status(df: pd.DataFrame):
    counts = df["in_stock"].value_counts().rename({True: "In Stock", False: "Out of Stock"})
    fig, ax = plt.subplots(figsize=(6, 6))
    colors = ["#55A868", "#C44E52"]
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90,
           colors=colors[:len(counts)], textprops={"fontsize": 11})
    ax.set_title("Stock Availability of Sampled Books")
    fig.tight_layout()
    fig.savefig(f"{VIZ_DIR}/chart6_stock_availability.png", dpi=150)
    plt.close(fig)


def run_all_charts(df: pd.DataFrame):
    chart_books_per_category(df)
    chart_price_distribution(df)
    chart_price_by_category_boxplot(df)
    chart_top_n_expensive(df)
    chart_avg_price_per_category(df)
    chart_stock_status(df)
    logger.info("Saved 6 charts to %s/", VIZ_DIR)


def answer_questions(df: pd.DataFrame):
    print("\n--- Answers to project questions ---")
    print(f"1) Total books sampled: {len(df)} across {df['category'].nunique()} categories")
    print(f"2) Most common category: {df['category'].value_counts().idxmax()} "
          f"({df['category'].value_counts().max()} books)")
    print(f"3) Cheapest book: {df.loc[df['price_gbp'].idxmin(), 'title']} "
          f"(£{df['price_gbp'].min():.2f})")
    print(f"4) Most expensive book: {df.loc[df['price_gbp'].idxmax(), 'title']} "
          f"(£{df['price_gbp'].max():.2f})")
    print(f"5) Average price overall: £{df['price_gbp'].mean():.2f} "
          f"(median £{df['price_gbp'].median():.2f})")
    print(f"6) % of sampled titles in stock: {df['in_stock'].mean()*100:.1f}%")
    dup_titles = df[df.duplicated(subset='title', keep=False)]
    print(f"7) Titles appearing more than once (same name, different edition/listing): "
          f"{dup_titles['title'].nunique()}")
    highest_avg_cat = df.groupby("category")["price_gbp"].mean().idxmax()
    print(f"8) Category with the highest average price: {highest_avg_cat}")


def main():
    df = load_clean()
    summary_statistics(df)
    answer_questions(df)
    run_all_charts(df)


if __name__ == "__main__":
    main()
