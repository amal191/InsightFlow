import pandas as pd


def generate_insights(df):

    insights = []

    total_revenue = df["revenue"].sum()

    # 1. Regional analysis
    region_revenue = df.groupby("region")["revenue"].sum()

    best_region = region_revenue.idxmax()
    best_region_share = (region_revenue.max() / total_revenue) * 100

    insights.append(
        f"{best_region} is the top-performing region, "
        f"generating {best_region_share:.2f}% of total revenue."
    )

    # 2. Channel analysis
    channel_revenue = df.groupby("channel")["revenue"].sum()

    best_channel = channel_revenue.idxmax()
    best_channel_share = (channel_revenue.max() / total_revenue) * 100

    insights.append(
        f"{best_channel} is the leading sales channel, "
        f"contributing {best_channel_share:.2f}% of total revenue."
    )

    return insights


def detect_performance_alerts(df):

    alerts = []

    # Regional performance benchmark
    region_revenue = df.groupby("region")["revenue"].sum()
    average_region_revenue = region_revenue.mean()

    for region, revenue in region_revenue.items():
        difference = (
            ((revenue - average_region_revenue) / average_region_revenue) * 100
            if average_region_revenue != 0
            else 0
        )

        if difference < -10:
            alerts.append(
                f"REGIONAL ALERT: {region} generates "
                f"{abs(difference):.2f}% less revenue than "
                f"the average region."
            )

    # Channel performance benchmark
    channel_revenue = df.groupby("channel")["revenue"].sum()
    average_channel_revenue = channel_revenue.mean()

    for channel, revenue in channel_revenue.items():
        difference = (
            ((revenue - average_channel_revenue) / average_channel_revenue) * 100
            if average_channel_revenue != 0
            else 0
        )

        if difference < -10:
            alerts.append(
                f"CHANNEL ALERT: {channel} generates "
                f"{abs(difference):.2f}% less revenue than "
                f"the average channel."
            )

    if not alerts:
        alerts.append("No significant performance alerts detected.")

    return alerts


def generate_recommendations(df):

    recommendations = []

    # Analyze sales channels
    channel_revenue = df.groupby("channel")["revenue"].sum()

    average_channel_revenue = channel_revenue.mean()

    for channel, revenue in channel_revenue.items():
        difference = (
            ((revenue - average_channel_revenue) / average_channel_revenue) * 100
            if average_channel_revenue != 0
            else 0
        )

        if difference < -10:
            recommendations.append(
                f"Investigate the {channel} channel. "
                f"Review order volume, conversion rates, "
                f"and partner performance to identify "
                f"the causes of its revenue gap."
            )

    # Analyze regions
    region_revenue = df.groupby("region")["revenue"].sum()

    average_region_revenue = region_revenue.mean()

    for region, revenue in region_revenue.items():
        difference = (
            ((revenue - average_region_revenue) / average_region_revenue) * 100
            if average_region_revenue != 0
            else 0
        )

        if difference < -10:
            recommendations.append(
                f"Investigate sales performance in {region}. "
                f"Compare customer demand, order volume, "
                f"and average order value with other regions."
            )

    if not recommendations:
        recommendations.append(
            "No major performance gaps identified. "
            "Continue monitoring business performance."
        )

    return recommendations


def detect_anomalies(df):

    if "revenue" not in df.columns:
        raise ValueError("Dataset must contain a 'revenue' column.")

    revenue = pd.to_numeric(df["revenue"], errors="coerce")
    valid_revenue = revenue.dropna()

    if len(valid_revenue) < 4:
        return []

    # 1. Statistical benchmarks
    q1 = valid_revenue.quantile(0.25)
    q3 = valid_revenue.quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    median_revenue = valid_revenue.median()

    # 2. Identify anomalous transactions
    anomalies = []

    for index, row in df.iterrows():
        value = revenue.loc[index]

        if pd.isna(value):
            continue

        if lower_bound <= value <= upper_bound:
            continue

        anomaly_type = "High Revenue" if value > upper_bound else "Low Revenue"

        deviation = (
            abs((value - median_revenue) / median_revenue) * 100
            if median_revenue != 0
            else None
        )

        # 3. Severity classification
        if deviation is None or deviation >= 100:
            severity = "High"
        elif deviation >= 50:
            severity = "Medium"
        else:
            severity = "Low"

        deviation_text = (
            f"{deviation:.2f}%"
            if deviation is not None
            else "Not calculable (zero median)"
        )

        # 4. Business impact classification
        if anomaly_type == "High Revenue":
            business_impact = "Potential Revenue Opportunity"

            explanation = (
                f"Revenue of {value:,.2f} is significantly above "
                f"the median of {median_revenue:,.2f}. "
                f"This transaction deviates by {deviation_text} "
                f"and exceeds the upper statistical threshold "
                f"of {upper_bound:,.2f}. "
                f"Verify the transaction before drawing conclusions."
            )

            recommendation = (
                "Verify the transaction amount, customer order, "
                "payment records and possible data-entry errors. "
                "If confirmed, investigate what drove this "
                "exceptional revenue."
            )

        else:
            business_impact = "Potential Revenue Shortfall"

            explanation = (
                f"Revenue of {value:,.2f} is significantly below "
                f"the median of {median_revenue:,.2f}. "
                f"This transaction deviates by {deviation_text} "
                f"and falls below the lower statistical threshold "
                f"of {lower_bound:,.2f}."
            )

            recommendation = (
                "Investigate order value, discounts, cancellations, "
                "customer behavior and transaction records "
                "to identify possible causes of the revenue shortfall."
            )

        # 5. Build anomaly intelligence record
        anomaly = {
            "Transaction Index": index,
            "Revenue": float(value),
            "Median Revenue": float(median_revenue),
            "Lower Bound": float(lower_bound),
            "Upper Bound": float(upper_bound),
            "Deviation (%)": (
                round(float(deviation), 2) if deviation is not None else None
            ),
            "Anomaly Type": anomaly_type,
            "Severity": severity,
            "Business Impact": business_impact,
            "Explanation": explanation,
            "Recommendation": recommendation,
        }

        # 6. Add transaction context
        for column in ["region", "channel", "date"]:
            if column in df.columns:
                anomaly[column.capitalize()] = row[column]

        anomalies.append(anomaly)

    return anomalies
