import pandas as pd

from insights import (
    detect_performance_alerts,
    generate_insights,
    generate_recommendations,
)

# Load dataset
df = pd.read_csv("data/demo_sales.csv")

# Business insights
insights = generate_insights(df)

print("\nINSIGHTFLOW AI — BUSINESS INSIGHTS\n")

for insight in insights:
    print("•", insight)

# Performance alerts
alerts = detect_performance_alerts(df)

print("\nINSIGHTFLOW AI — SMART ALERTS\n")

for alert in alerts:
    print("⚠", alert)

# Business recommendations
recommendations = generate_recommendations(df)

print("\nINSIGHTFLOW AI — RECOMMENDATIONS\n")

for recommendation in recommendations:
    print("→", recommendation)
