"""Databricks Delta Lake medallion pipeline (Bronze/Silver/Gold).

Local mode uses pandas for a runnable demo; on Databricks the same
cleaning logic feeds Delta tables with MERGE INTO for deduplication.
"""
import argparse
import os

import pandas as pd


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.dropna(subset=["order_id", "customer_id"]).copy()
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df = df.dropna(subset=["amount"])
    df = df.drop_duplicates(subset=["order_id"], keep="last")
    df["order_date"] = pd.to_datetime(df["order_date"])
    return df


def gold(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby([df["order_date"].dt.date.rename("order_date"), "region"], as_index=False)
        .agg(orders=("order_id", "count"), revenue=("amount", "sum"))
        .sort_values(["order_date", "region"])
    )


MERGE_SQL = """
MERGE INTO silver.sales AS target
USING bronze.sales_deduped AS source
ON target.order_id = source.order_id
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *
"""


def run(input_path: str, out_dir: str) -> pd.DataFrame:
    bronze = pd.read_csv(input_path)
    silver = clean(bronze)
    gold_df = gold(silver)
    os.makedirs(out_dir, exist_ok=True)
    bronze.to_csv(os.path.join(out_dir, "bronze_sales.csv"), index=False)
    silver.to_csv(os.path.join(out_dir, "silver_sales.csv"), index=False)
    gold_df.to_csv(os.path.join(out_dir, "gold_daily_region.csv"), index=False)
    return gold_df


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/sales.csv")
    parser.add_argument("--out", default="out")
    args = parser.parse_args()
    print(run(args.input, args.out).to_string(index=False))
