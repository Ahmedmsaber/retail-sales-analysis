# Retail Sales Analysis — Superstore

An exploratory data analysis of four years of retail order data, answering concrete business questions about categories, regions, products and discounting — with every figure below taken from the actual analysis run.

## Overview

The analysis script (`analysis.py`) cleans the raw order data (parsing dates, removing duplicates and unused columns, deriving month/year fields) and then answers five business questions, saving a chart for each:

1. How are sales and profit distributed across categories and sub-categories?
2. Which regions and customer segments perform best?
3. How do sales and profit trend over time?
4. What are the top products by sales and by profit — and the biggest loss-makers?
5. How do discounts affect profit?

## Dataset

- **Source:** the "Sample — Superstore" dataset (originally a Tableau sample dataset, widely mirrored from Kaggle), downloaded from a public Hugging Face mirror (`An-j96/SuperstoreData`).
- **Size:** 9,994 order lines × 21 columns, covering **2014-01-03 to 2017-12-30**: 5,009 unique orders, 793 customers, 1,862 products.
- **Headline totals:** **$2,297,201** in sales and **$286,397** in profit (12.5% margin).

## Key insights

**Categories.** Technology is both the largest and the most profitable category ($836,154 sales, $145,455 profit), followed closely on profit by Office Supplies ($122,491). Furniture sells well ($742,000) but earns almost nothing — only $18,451 profit (2.5% margin).

**Loss-making sub-categories.** Three sub-categories lose money overall: **Tables (−$17,725)**, Bookcases (−$3,473) and Supplies (−$1,189). Tables alone wipe out most of Furniture's profit. The most profitable sub-categories are Copiers ($55,618), Phones ($44,516) and Accessories ($41,937).

![Sales and profit by category](images/sales_profit_by_category.png)
![Profit by sub-category](images/profit_by_subcategory.png)

**Regions & segments.** The West is the strongest region ($725,458 sales, $108,418 profit); the Central region has the weakest margin (7.9%). The Consumer segment drives half of all sales ($1,161,401), while Home Office customers have the best margin (14.0%).

**Trend.** Sales grew from $484,247 (2014) to **$733,215 (2017)** — about +51% over four years — with a strong seasonal peak every November–December, visible in the monthly chart.

![Monthly sales and profit trend](images/monthly_sales_profit_trend.png)

**Products.** The single best product is the Canon imageCLASS 2200 Advanced Copier: $61,600 in sales and $25,200 in profit. The worst is the Cubify CubeX 3D Printer (Double Head), which lost **−$8,880**. High sales do not guarantee profit: the Cisco TelePresence System EX90 sold $22,638 but lost −$1,811.

![Top 10 products by sales](images/top_products_by_sales.png)

**Discounts are the biggest profit leak.** Order lines with no discount average **+$66.90** profit. Lines discounted by 30% or more are 13.9% of all lines and lost **−$135,376 in total** — nearly half of the company's entire profit. Overall, 18.7% of order lines lost money. Capping deep discounts on Furniture/Tables would be the fastest profit improvement available in this data.

![Average profit by discount level](images/profit_by_discount.png)

## Project structure

```
retail-sales-analysis/
├── data/superstore_sales.csv   # raw dataset
├── analysis.py                 # cleaning + all analysis and charts
├── images/                     # generated charts
└── requirements.txt
```

## How to run

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

python analysis.py              # prints all figures, saves charts to images/
```

## Tech stack

Python · pandas · NumPy · matplotlib · seaborn
