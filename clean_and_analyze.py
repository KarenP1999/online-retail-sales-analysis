import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

pd.set_option("display.width", 120)

orders = pd.read_csv("orders_raw.csv", parse_dates=["order_date", "ship_date"])

print("=== BEFORE CLEANING ===")
print("Rows:", len(orders))
print("Duplicates:", orders.duplicated().sum())
print("Missing ship_date:", orders["ship_date"].isna().sum())

# --- Cleaning steps ---
orders_clean = orders.drop_duplicates()
# Fill missing ship_date with order_date + median ship_days for that category
median_ship = orders_clean.groupby("category")["ship_days"].transform("median")
orders_clean["ship_date"] = orders_clean["ship_date"].fillna(
    orders_clean["order_date"] + pd.to_timedelta(median_ship, unit="D")
)
orders_clean["order_date"] = pd.to_datetime(orders_clean["order_date"])
orders_clean["ship_date"] = pd.to_datetime(orders_clean["ship_date"])
orders_clean["order_month"] = orders_clean["order_date"].dt.to_period("M").astype(str)

print("\n=== AFTER CLEANING ===")
print("Rows:", len(orders_clean))
print("Duplicates:", orders_clean.duplicated().sum())
print("Missing ship_date:", orders_clean["ship_date"].isna().sum())

orders_clean.to_csv("orders_clean_for_powerbi.csv", index=False)

# --- EDA / KPIs ---
total_sales = orders_clean["sales"].sum()
total_profit = orders_clean["profit"].sum()
profit_margin = total_profit / total_sales * 100
avg_order_value = orders_clean.groupby("order_id")["sales"].sum().mean()

print(f"\nTotal Sales: ${total_sales:,.0f}")
print(f"Total Profit: ${total_profit:,.0f}")
print(f"Profit Margin: {profit_margin:.1f}%")
print(f"Avg Order Value: ${avg_order_value:,.2f}")

# --- Chart 1: Monthly sales trend ---
monthly = orders_clean.groupby("order_month")[["sales","profit"]].sum().reset_index()
plt.figure(figsize=(10,5))
plt.plot(monthly["order_month"], monthly["sales"], marker="o", label="Sales")
plt.plot(monthly["order_month"], monthly["profit"], marker="o", label="Profit")
plt.xticks(rotation=45, ha="right")
plt.title("Monthly Sales & Profit Trend")
plt.ylabel("USD")
plt.legend()
plt.tight_layout()
plt.savefig("chart1_monthly_trend.png", dpi=150)
plt.close()

# --- Chart 2: Sales by category ---
cat_sales = orders_clean.groupby("category")["sales"].sum().sort_values(ascending=False)
plt.figure(figsize=(8,5))
cat_sales.plot(kind="bar", color="#4C72B0")
plt.title("Total Sales by Category")
plt.ylabel("Sales (USD)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("chart2_sales_by_category.png", dpi=150)
plt.close()

# --- Chart 3: Sales by region ---
region_sales = orders_clean.groupby("region")["sales"].sum().sort_values(ascending=False)
plt.figure(figsize=(7,7))
plt.pie(region_sales, labels=region_sales.index, autopct="%1.1f%%", startangle=90)
plt.title("Sales Share by Region")
plt.tight_layout()
plt.savefig("chart3_sales_by_region.png", dpi=150)
plt.close()

# --- Chart 4: Top 10 products by profit ---
top_products = orders_clean.groupby("product_name")["profit"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(9,5))
top_products.sort_values().plot(kind="barh", color="#55A868")
plt.title("Top 10 Products by Profit")
plt.xlabel("Profit (USD)")
plt.tight_layout()
plt.savefig("chart4_top_products.png", dpi=150)
plt.close()

print("\nCharts saved.")
