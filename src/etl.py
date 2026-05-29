from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"


def load_sales() -> pd.DataFrame:
    path = DATA_DIR / "retail_sales.csv"
    if not path.exists():
        from src.data_generator import DATA_DIR as _  # triggers generation when run directly
    df = pd.read_csv(path, parse_dates=["order_date"])
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    df["year"] = df["order_date"].dt.year
    df["profit_margin"] = (df["profit"] / df["revenue"]).round(4)
    return df


def load_inventory() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "inventory.csv")


def monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("month", as_index=False)
        .agg(revenue=("revenue", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique"), customers=("customer_id", "nunique"))
        .sort_values("month")
    )


def export_excel_report(output_path: str | Path = BASE_DIR / "docs" / "executive_report.xlsx") -> Path:
    df = load_sales()
    inv = load_inventory()
    monthly = monthly_summary(df)
    category = df.groupby("category", as_index=False).agg(revenue=("revenue", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique"))
    region = df.groupby("region", as_index=False).agg(revenue=("revenue", "sum"), profit=("profit", "sum"), customers=("customer_id", "nunique"))
    output_path = Path(output_path)
    output_path.parent.mkdir(exist_ok=True)
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        monthly.to_excel(writer, sheet_name="Monthly KPIs", index=False)
        category.to_excel(writer, sheet_name="Category Performance", index=False)
        region.to_excel(writer, sheet_name="Region Performance", index=False)
        inv.to_excel(writer, sheet_name="Inventory", index=False)
    return output_path


if __name__ == "__main__":
    print(export_excel_report())
