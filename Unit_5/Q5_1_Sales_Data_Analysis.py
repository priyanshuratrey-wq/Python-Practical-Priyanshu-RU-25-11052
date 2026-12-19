# Unit: 5 | Question: 5.1
# End-to-end sales data cleaning and aggregation

import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-02", "South", "Stationery", "Notebook", 10, 60],
    [1003, "2026-01-03", "East", "Electronics", "Keyboard", 2, 900],
    [1004, "2026-01-04", "West", "Furniture", "Chair", 1, 2500],
    [1005, "2026-01-05", "North", "Stationery", "Pen", 20, 15],
    [1006, "2026-01-06", "South", "Electronics", "Mouse", np.nan, 500],
    [1007, "2026-01-07", "East", "Furniture", "Desk", 2, np.nan],
    [1008, "2026-01-08", "West", "Stationery", "Notebook", 8, 60],
    [1009, "2026-01-09", "North", "Electronics", "Monitor", 2, 7000],
    [1010, "2026-01-10", "South", "Furniture", "Chair", 3, 2500],
    [1011, "2026-01-11", "East", "Stationery", "Pen", 15, 15],
    [1012, "2026-01-12", "West", "Electronics", "Keyboard", 4, 900],
    [1013, "2026-01-13", "North", "Furniture", "Desk", 1, 4500],
    [1014, "2026-01-14", "South", "Stationery", "Notebook", 12, 60],
    [1015, "2026-01-15", "East", "Electronics", "Mouse", 5, 500],
    [1015, "2026-01-15", "East", "Electronics", "Mouse", 5, 500],
    [1002, "2026-01-02", "South", "Stationery", "Notebook", 10, 60]
]

columns = ["Order_ID", "Date", "Region", "Category", "Product",
           "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))
print("\\nMissing values before cleaning:")
print(df.isna().sum())

# Remove the two intentional duplicate rows.
df = df.drop_duplicates().copy()

# Impute numeric missing values with medians and text with modes.
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
for col in ["Region", "Category", "Product"]:
    df[col] = df[col].fillna(df[col].mode()[0])

df["Date"] = pd.to_datetime(df["Date"])
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\\n--- CLEANED DATA ---")
print(df.to_string(index=False))
print("\\nUsing loc (North region):")
print(df.loc[df["Region"] == "North", ["Order_ID", "Total_Sales"]])
print("\\nUsing iloc (first five rows):")
print(df.iloc[:5, :])

print("\\n--- REGION SUMMARY ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\\n--- CATEGORY SUMMARY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe(include="all"))

df.to_csv("cleaned_sales.csv", index=False)
print("\\nCleaned data saved to cleaned_sales.csv")
