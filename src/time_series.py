import pandas as pd


def analyze_time_series(df):

    # Validate required columns
    required_columns = ["month", "revenue", "orders"]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    data = df.copy()

    # Convert month into datetime
    data["month"] = pd.to_datetime(data["month"], errors="coerce")

    # Remove invalid dates and missing numerical values
    data = data.dropna(subset=["month", "revenue", "orders"])

    if data.empty:
        raise ValueError("No valid monthly data available.")

    # Aggregate data by month
    monthly_data = (
        data.groupby(data["month"].dt.to_period("M"))
        .agg(revenue=("revenue", "sum"), orders=("orders", "sum"))
        .sort_index()
    )

    # Calculate month-over-month growth
    monthly_data["revenue_growth"] = monthly_data["revenue"].pct_change() * 100

    # Identify best and weakest months
    best_month = monthly_data["revenue"].idxmax()
    weakest_month = monthly_data["revenue"].idxmin()

    # Identify overall revenue trend
    if len(monthly_data) < 2:
        trend = "Insufficient data"

    else:
        first_revenue = monthly_data["revenue"].iloc[0]
        last_revenue = monthly_data["revenue"].iloc[-1]

        if first_revenue == 0:
            trend = "Inconclusive"

        else:
            overall_change = ((last_revenue - first_revenue) / abs(first_revenue)) * 100

            if overall_change > 5:
                trend = "Increasing"

            elif overall_change < -5:
                trend = "Decreasing"

            else:
                trend = "Stable"

    results = {
        "monthly_data": monthly_data,
        "best_month": str(best_month),
        "weakest_month": str(weakest_month),
        "trend": trend,
    }

    return results
