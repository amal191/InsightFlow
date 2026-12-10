import pandas as pd

from data_profiler import profile_dataset

df = pd.read_csv("data/demo_sales.csv")

profile = profile_dataset(df)

print("\nINSIGHTFLOW AI — DATASET PROFILE\n")

print("Rows:", profile["rows"])
print("Columns:", profile["columns"])

print("\nNumerical columns:")
print(profile["numerical_columns"])

print("\nCategorical columns:")
print(profile["categorical_columns"])

print("\nMissing values:")
print(profile["missing_values"])

print("\nDuplicate rows:")
print(profile["duplicate_rows"])

print("\nNumerical statistics:")
for column, stats in profile["numerical_summary"].items():
    print(f"\n{column}:")
    for metric, value in stats.items():
        print(f"  {metric}: {value}")

print("\nUnique categories:")
print(profile["categorical_summary"])
