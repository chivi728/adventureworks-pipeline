import pandas as pd
from db_connection import get_connection
import os

def load_query(filename):
    with open(f"queries/{filename}", "r") as f:
        return f.read()

def extract(query_file):
    conn = get_connection()
    df = pd.read_sql(load_query(query_file), conn)
    conn.close()
    return df

def transform_monthly(df):
    df["period"] = pd.to_datetime(
        df["year"].astype(str) + "-" + df["month"].astype(str).str.zfill(2)
    )
    df = df.sort_values("period").reset_index(drop=True)
    return df

def transform_region(df):
    df["total_revenue"] = df["total_revenue"].round(2)
    df = df.sort_values("total_revenue", ascending=False).reset_index(drop=True)
    return df

def load(df, filename):
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(output_dir, exist_ok=True)
    df.to_csv(os.path.join(output_dir, filename), index=False)
    print(f"Saved → output/{filename} ({len(df)} rows)")

def run_pipeline():
    print("--- Starting Pipeline ---")

    print("Extracting monthly revenue...")
    df_monthly = extract("monthly_revenue.sql")
    df_monthly = transform_monthly(df_monthly)
    load(df_monthly, "monthly_revenue.csv")

    print("Extracting sales by region...")
    df_region = extract("sales_by_region.sql")
    df_region = transform_region(df_region)
    load(df_region, "sales_by_region.csv")

    print("--- Pipeline Complete ---")

if __name__ == "__main__":
    run_pipeline()