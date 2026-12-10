import pandas as pd

from time_series import analyze_time_series

# Load dataset
df = pd.read_csv("data/demo_sales.csv")

# Run time-series analysis
results = analyze_time_series(df)

monthly_data = results["monthly_data"]

print("\nINSIGHTFLOW AI — TIME SERIES ANALYSIS\n")

print("MONTHLY PERFORMANCE")

print(monthly_data.round(2).to_string())

print("\nBEST PERFORMING MONTH:")
print(results["best_month"])

print("\nLOWEST PERFORMING MONTH:")
print(results["weakest_month"])

print("\nREVENUE TREND:")
print(results["trend"])
