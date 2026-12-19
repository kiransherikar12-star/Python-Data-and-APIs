import numpy as np
import pandas as pd


def clean_sales_data(data: pd.DataFrame) -> pd.DataFrame:
    """Clean a sales DataFrame using simple, reusable Pandas operations."""
    df = data.copy()
    df.columns = [str(column).strip().lower().replace(" ", "_") for column in df.columns]
    df = df.drop_duplicates()

    for column in ("quantity", "unit_price", "sales"):
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    if "order_date" in df.columns:
        df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

    for column in df.select_dtypes(include=["object"]).columns:
        df[column] = df[column].fillna("Unknown").astype(str).str.strip()

    for column in ("quantity", "unit_price", "sales"):
        if column in df.columns:
            median = df[column].median()
            df[column] = df[column].fillna(0 if pd.isna(median) else median)

    if {"quantity", "unit_price"}.issubset(df.columns):
        if "sales" not in df.columns:
            df["sales"] = df["quantity"] * df["unit_price"]
        else:
            missing_sales = df["sales"].isna()
            df.loc[missing_sales, "sales"] = (
                df.loc[missing_sales, "quantity"] * df.loc[missing_sales, "unit_price"]
            )
    return df


def create_summary(df: pd.DataFrame) -> dict:
    """Return key numeric sales metrics."""
    total_sales = float(np.sum(df["sales"].to_numpy()))
    total_quantity = int(np.sum(df["quantity"].to_numpy()))
    order_count = len(df)
    return {
        "total_sales": total_sales,
        "total_quantity": total_quantity,
        "average_order_value": total_sales / order_count if order_count else 0.0,
    }
