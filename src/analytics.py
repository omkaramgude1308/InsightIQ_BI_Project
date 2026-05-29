import pandas as pd


def kpi_cards(df: pd.DataFrame) -> dict:
    revenue = df["revenue"].sum()
    profit = df["profit"].sum()
    orders = df["order_id"].nunique()
    customers = df["customer_id"].nunique()
    margin = profit / revenue if revenue else 0
    return {
        "Revenue": revenue,
        "Profit": profit,
        "Orders": orders,
        "Customers": customers,
        "Profit Margin": margin,
    }


def top_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (
        df.groupby(["category", "product"], as_index=False)
        .agg(revenue=("revenue", "sum"), profit=("profit", "sum"), units_sold=("quantity", "sum"))
        .sort_values("revenue", ascending=False)
        .head(n)
    )


def customer_segments(df: pd.DataFrame) -> pd.DataFrame:
    c = (
        df.groupby("customer_id", as_index=False)
        .agg(total_spend=("revenue", "sum"), orders=("order_id", "nunique"), last_order=("order_date", "max"))
    )
    c["segment"] = pd.qcut(c["total_spend"], q=4, labels=["Low", "Medium", "High", "VIP"])
    return c


def ai_style_insights(df: pd.DataFrame) -> list[str]:
    insights = []
    cat = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    reg = df.groupby("region")["profit"].sum().sort_values(ascending=False)
    ch = df.groupby("channel")["revenue"].sum().sort_values(ascending=False)
    monthly = df.groupby("month")["revenue"].sum().sort_index()
    if len(monthly) >= 2:
        growth = (monthly.iloc[-1] - monthly.iloc[-2]) / monthly.iloc[-2]
        direction = "increased" if growth >= 0 else "decreased"
        insights.append(f"Revenue {direction} by {abs(growth):.1%} compared with the previous month.")
    insights.append(f"{cat.index[0]} is the highest revenue category, contributing ${cat.iloc[0]:,.0f}.")
    insights.append(f"{reg.index[0]} is the most profitable region with ${reg.iloc[0]:,.0f} profit.")
    insights.append(f"{ch.index[0]} is the strongest sales channel by revenue.")
    return insights
