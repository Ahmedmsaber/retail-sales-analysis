"""
Retail Sales Analysis — Superstore dataset.

Cleans the raw order data and answers a set of business questions with
charts (saved to images/) and printed figures:

    1. How are sales and profit distributed across categories?
    2. Which regions and segments perform best?
    3. How do sales and profit trend over time (monthly)?
    4. What are the top / bottom products by sales and profit?
    5. How do discounts affect profit?

Run:
    python analysis.py
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATA_PATH = os.path.join("data", "superstore_sales.csv")
IMG_DIR = "images"
sns.set_theme(style="whitegrid")


def money(x: float) -> str:
    return f"${x:,.0f}"


def main() -> None:
    os.makedirs(IMG_DIR, exist_ok=True)

    # ---------------- Load & clean ---------------------------------------
    df = pd.read_csv(DATA_PATH)
    print(f"Raw data: {df.shape[0]} rows x {df.shape[1]} columns")

    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])
    df = df.drop_duplicates()
    df = df.drop(columns=["Row ID", "Country", "Postal Code"])
    df["YearMonth"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    df["Year"] = df["Order Date"].dt.year

    print(f"Clean data: {df.shape[0]} rows, "
          f"{df['Order Date'].min().date()} to {df['Order Date'].max().date()}")
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    print(f"Total sales: {money(total_sales)} | Total profit: {money(total_profit)} "
          f"| Margin: {total_profit / total_sales:.1%}")
    print(f"Unique orders: {df['Order ID'].nunique()} | "
          f"Customers: {df['Customer ID'].nunique()} | "
          f"Products: {df['Product ID'].nunique()}")

    # ---------------- Q1: sales & profit by category ---------------------
    by_cat = df.groupby("Category")[["Sales", "Profit"]].sum().sort_values(
        "Sales", ascending=False)
    print("\n--- Sales & profit by category ---")
    print(by_cat.round(0).to_string())

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    sns.barplot(data=by_cat.reset_index(), x="Category", y="Sales",
                hue="Category", palette="viridis", legend=False, ax=axes[0])
    axes[0].set_title("Sales by Category")
    sns.barplot(data=by_cat.reset_index(), x="Category", y="Profit",
                hue="Category", palette="viridis", legend=False, ax=axes[1])
    axes[1].set_title("Profit by Category")
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "sales_profit_by_category.png"), dpi=120)
    plt.close()

    # Sub-category profit (shows loss-makers such as Tables)
    by_sub = df.groupby("Sub-Category")["Profit"].sum().sort_values()
    print("\n--- Profit by sub-category ---")
    print(by_sub.round(0).to_string())

    plt.figure(figsize=(8, 6))
    colors = ["#c0392b" if v < 0 else "#27ae60" for v in by_sub.values]
    sns.barplot(x=by_sub.values, y=by_sub.index, hue=by_sub.index,
                palette=colors, legend=False)
    plt.title("Profit by Sub-Category")
    plt.xlabel("Profit ($)")
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "profit_by_subcategory.png"), dpi=120)
    plt.close()

    # ---------------- Q2: region & segment -------------------------------
    by_region = df.groupby("Region")[["Sales", "Profit"]].sum().sort_values(
        "Sales", ascending=False)
    print("\n--- Sales & profit by region ---")
    print(by_region.round(0).to_string())

    plt.figure(figsize=(7, 4))
    sns.barplot(data=by_region.reset_index(), x="Region", y="Sales",
                hue="Region", palette="viridis", legend=False)
    plt.title("Sales by Region")
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "sales_by_region.png"), dpi=120)
    plt.close()

    by_segment = df.groupby("Segment")[["Sales", "Profit"]].sum().sort_values(
        "Sales", ascending=False)
    print("\n--- Sales & profit by segment ---")
    print(by_segment.round(0).to_string())

    # ---------------- Q3: monthly trend ----------------------------------
    monthly = df.groupby("YearMonth")[["Sales", "Profit"]].sum()
    print("\n--- Yearly totals ---")
    print(df.groupby("Year")[["Sales", "Profit"]].sum().round(0).to_string())

    fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    axes[0].plot(monthly.index, monthly["Sales"], color="#2c7fb8")
    axes[0].set_title("Monthly Sales")
    axes[0].set_ylabel("Sales ($)")
    axes[1].plot(monthly.index, monthly["Profit"], color="#31a354")
    axes[1].axhline(0, color="grey", linewidth=0.8)
    axes[1].set_title("Monthly Profit")
    axes[1].set_ylabel("Profit ($)")
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "monthly_sales_profit_trend.png"), dpi=120)
    plt.close()

    # ---------------- Q4: top / bottom products --------------------------
    by_product = (df.groupby("Product Name")[["Sales", "Profit"]]
                  .sum())
    top_sales = by_product.sort_values("Sales", ascending=False).head(10)
    top_profit = by_product.sort_values("Profit", ascending=False).head(10)
    bottom_profit = by_product.sort_values("Profit").head(10)
    print("\n--- Top 10 products by sales ---")
    print(top_sales.round(0).to_string())
    print("\n--- Top 10 products by profit ---")
    print(top_profit.round(0).to_string())
    print("\n--- Bottom 10 products by profit (biggest losses) ---")
    print(bottom_profit.round(0).to_string())

    plt.figure(figsize=(9, 5))
    plot_df = top_sales.iloc[::-1]
    sns.barplot(x=plot_df["Sales"], y=[n[:45] for n in plot_df.index],
                hue=[n[:45] for n in plot_df.index], palette="viridis",
                legend=False)
    plt.title("Top 10 Products by Sales")
    plt.xlabel("Sales ($)")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "top_products_by_sales.png"), dpi=120)
    plt.close()

    # ---------------- Q5: discount vs profit ------------------------------
    discount_profit = df.groupby("Discount")["Profit"].mean()
    no_discount_profit = df.loc[df["Discount"] == 0, "Profit"].mean()
    high_discount = df.loc[df["Discount"] >= 0.3]
    print(f"\nAverage profit per order line with no discount: "
          f"${no_discount_profit:.2f}")
    print(f"Share of order lines with discount >= 30%: "
          f"{len(high_discount) / len(df):.1%}, their total profit: "
          f"{money(high_discount['Profit'].sum())}")
    loss_share = (df["Profit"] < 0).mean()
    print(f"Share of order lines that lost money: {loss_share:.1%}")

    plt.figure(figsize=(7, 4))
    sns.barplot(x=discount_profit.index.astype(str), y=discount_profit.values,
                hue=discount_profit.index.astype(str), palette="magma",
                legend=False)
    plt.title("Average Profit by Discount Level")
    plt.xlabel("Discount")
    plt.ylabel("Avg profit per order line ($)")
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "profit_by_discount.png"), dpi=120)
    plt.close()

    print(f"\nCharts saved to {IMG_DIR}/")


if __name__ == "__main__":
    main()
