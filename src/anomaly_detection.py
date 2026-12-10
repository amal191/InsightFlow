import pandas as pd


def detect_business_anomalies(df, columns=None, min_observations=8):
    """
    Detect unusual business values using the Interquartile Range method.

    Returns a DataFrame containing detected anomalies and their context.
    """

    if columns is None:
        columns = ["revenue", "orders", "satisfaction"]

    available_columns = [column for column in columns if column in df.columns]

    anomalies = []

    for column in available_columns:
        values = pd.to_numeric(df[column], errors="coerce").dropna()

        if len(values) < min_observations:
            continue

        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)

        iqr = q3 - q1

        if iqr <= 0:
            continue

        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)

        extreme_lower = q1 - (3 * iqr)
        extreme_upper = q3 + (3 * iqr)

        for index, value in values.items():
            if value < lower_bound:
                direction = "Unusually Low"

                severity = "High" if value < extreme_lower else "Moderate"

            elif value > upper_bound:
                direction = "Unusually High"

                severity = "High" if value > extreme_upper else "Moderate"

            else:
                continue

            anomaly = {
                "row_index": index,
                "metric": column,
                "observed_value": round(float(value), 2),
                "lower_bound": round(float(lower_bound), 2),
                "upper_bound": round(float(upper_bound), 2),
                "direction": direction,
                "severity": severity,
            }

            for dimension in ["month", "region", "channel"]:
                if dimension in df.columns:
                    anomaly[dimension] = df.loc[index, dimension]

            anomalies.append(anomaly)

    result = pd.DataFrame(anomalies)

    if not result.empty:
        result = result.sort_values(
            by=["severity", "metric"], ascending=[True, True]
        ).reset_index(drop=True)

    return result


def generate_anomaly_explanations(anomalies):

    explanations = []

    if anomalies.empty:
        return [
            "No statistical anomalies were detected. Continue monitoring business performance."
        ]

    for _, anomaly in anomalies.iterrows():
        metric = anomaly["metric"]
        value = anomaly["observed_value"]
        direction = anomaly["direction"]
        severity = anomaly["severity"]

        context = []

        for dimension in ["month", "region", "channel"]:
            if dimension in anomaly.index and pd.notna(anomaly[dimension]):
                context.append(f"{dimension}: {anomaly[dimension]}")

        location = ", ".join(context)

        explanation = (
            f"{severity} {metric} anomaly: "
            f"{direction.lower()} value of {value}. "
            f"Business context: {location}. "
            f"Investigate the underlying business factors."
        )

        explanations.append(explanation)

    return explanations
