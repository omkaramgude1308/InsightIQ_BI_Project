import pandas as pd
from sklearn.linear_model import LinearRegression


def forecast_monthly_revenue(monthly_df: pd.DataFrame, periods: int = 3) -> pd.DataFrame:
    df = monthly_df.copy().sort_values("month")
    df["month_date"] = pd.to_datetime(df["month"] + "-01")
    df["t"] = range(len(df))
    model = LinearRegression()
    model.fit(df[["t"]], df["revenue"])
    future_t = list(range(len(df), len(df) + periods))
    future_dates = pd.date_range(df["month_date"].max() + pd.offsets.MonthBegin(1), periods=periods, freq="MS")
    pred = model.predict(pd.DataFrame({"t": future_t}))
    return pd.DataFrame({"month": future_dates.strftime("%Y-%m"), "forecast_revenue": pred.round(2)})
