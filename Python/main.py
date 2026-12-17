"""Sales Data Analysis using Python.
Run: python main.py
Input: sales_data.csv (in the same folder)
Outputs: cleaned_sales_data.csv, sales_by_month.csv, sales_by_product.csv,
         sales_analysis_dashboard.png, analysis_summary.txt
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "sales_data.csv"


def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError("Place sales_data.csv in the same folder as main.py")

    df = pd.read_csv(DATA_FILE)
    required = ["Order ID", "Order Date", "Customer Name", "Product", "Category",
                "Region", "Quantity", "Unit Price", "Discount", "Sales", "Profit"]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")

    # Clean and prepare data
    df = df.drop_duplicates().copy()
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    for col in ["Quantity", "Unit Price", "Discount", "Sales", "Profit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Order Date", "Product", "Sales", "Profit"])
    df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    order_count = df["Order ID"].nunique()
    avg_order_value = df.groupby("Order ID")["Sales"].sum().mean()
    profit_margin = (total_profit / total_sales * 100) if total_sales else 0

    monthly = df.groupby("Month", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    by_product = df.groupby("Product", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    by_product = by_product.sort_values("Sales", ascending=False)
    by_region = df.groupby("Region", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    by_category = df.groupby("Category", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    by_customer = df.groupby("Customer Name", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    by_customer = by_customer.sort_values("Sales", ascending=False).head(5)

    df.to_csv(BASE_DIR / "cleaned_sales_data.csv", index=False)
    monthly.to_csv(BASE_DIR / "sales_by_month.csv", index=False)
    by_product.to_csv(BASE_DIR / "sales_by_product.csv", index=False)

    plt.rcParams.update({"font.size": 9, "axes.titlesize": 11, "figure.titlesize": 16})
    fig, axes = plt.subplots(2, 2, figsize=(13, 8))
    fig.suptitle("Sales Analysis Dashboard | Python", fontweight="bold")

    axes[0, 0].plot(monthly["Month"], monthly["Sales"], marker="o", linewidth=1.8, label="Sales")
    axes[0, 0].plot(monthly["Month"], monthly["Profit"], marker="o", linewidth=1.5, label="Profit")
    axes[0, 0].set_title("Monthly Sales and Profit")
    axes[0, 0].set_ylabel("Amount")
    axes[0, 0].tick_params(axis="x", rotation=60)
    axes[0, 0].legend()
    axes[0, 0].grid(alpha=.25)

    top_products = by_product.head(7).sort_values("Sales")
    axes[0, 1].barh(top_products["Product"], top_products["Sales"])
    axes[0, 1].set_title("Top Products by Sales")
    axes[0, 1].set_xlabel("Sales")

    region_sorted = by_region.sort_values("Sales", ascending=False)
    axes[1, 0].bar(region_sorted["Region"], region_sorted["Sales"])
    axes[1, 0].set_title("Sales by Region")
    axes[1, 0].set_ylabel("Sales")

    category_sorted = by_category.sort_values("Sales", ascending=False)
    axes[1, 1].bar(category_sorted["Category"], category_sorted["Sales"])
    axes[1, 1].set_title("Sales by Category")
    axes[1, 1].tick_params(axis="x", rotation=15)
    axes[1, 1].set_ylabel("Sales")

    fig.tight_layout(rect=[0, 0, 1, .95])
    fig.savefig(BASE_DIR / "sales_analysis_dashboard.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    summary = [
        "SALES ANALYSIS SUMMARY",
        "======================",
        f"Rows analyzed: {len(df):,}",
        f"Unique orders: {order_count:,}",
        f"Total sales: ${total_sales:,.2f}",
        f"Total profit: ${total_profit:,.2f}",
        f"Average order value: ${avg_order_value:,.2f}",
        f"Profit margin: {profit_margin:.2f}%",
        f"Top product by sales: {by_product.iloc[0]['Product']}",
        f"Top region by sales: {region_sorted.iloc[0]['Region']}",
        "",
        "Generated files: cleaned_sales_data.csv, sales_by_month.csv, sales_by_product.csv, sales_analysis_dashboard.png"
    ]
    (BASE_DIR / "analysis_summary.txt").write_text("\n".join(summary), encoding="utf-8")
    print("Analysis completed successfully. Outputs saved in:", BASE_DIR)
    print("\n".join(summary[2:10]))


if __name__ == "__main__":
    main()
