import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("output", exist_ok=True)
sns.set_theme(style="whitegrid")

def plot_monthly_revenue():
    df = pd.read_csv("output/monthly_revenue.csv", parse_dates=["period"])

    fig, ax1 = plt.subplots(figsize=(12, 5))

    sns.lineplot(data=df, x="period", y="total_revenue", ax=ax1, color="steelblue", linewidth=2)
    ax1.set_title("Monthly Revenue (Last 2 Years)", fontsize=14)
    ax1.set_xlabel("Month")
    ax1.set_ylabel("Revenue ($)")
    ax1.tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.savefig("output/monthly_revenue.png", dpi=150)
    print("Saved → output/monthly_revenue.png")
    plt.show()

def plot_sales_by_region():
    df = pd.read_csv("output/sales_by_region.csv")

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(data=df, x="total_revenue", y="territory", palette="Blues_d", ax=ax)
    ax.set_title("Sales by Territory (Last 2 Years)", fontsize=14)
    ax.set_xlabel("Total Revenue ($)")
    ax.set_ylabel("Territory")

    plt.tight_layout()
    plt.savefig("output/sales_by_region.png", dpi=150)
    print("Saved → output/sales_by_region.png")
    plt.show()

if __name__ == "__main__":
    plot_monthly_revenue()
    plot_sales_by_region()