# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import os

import numpy as np
import pandas as pd

FOLDER = os.path.dirname(os.path.abspath(__file__))

products = [("Electronics", "Mouse", 500), ("Electronics", "Keyboard", 900),
            ("Stationery", "Notebook", 60), ("Stationery", "Pen", 20),
            ("Furniture", "Chair", 2500)]
regions = ["North", "South", "East", "West"]

rows = []
for i in range(18):
    category, product, price = products[i % 5]
    rows.append({"Order_ID": 1001 + i,
                 "Date": pd.Timestamp("2026-11-01") + pd.Timedelta(days=i),
                 "Region": regions[i % 4], "Category": category, "Product": product,
                 "Units_Sold": (i * 7) % 12 + 1, "Unit_Price": price})
df = pd.DataFrame(rows)

# Introduce missing values and 2 duplicate rows on purpose
df.loc[[2, 9], "Units_Sold"] = np.nan
df.loc[5, "Unit_Price"] = np.nan
df.loc[11, "Region"] = np.nan
df = pd.concat([df, df.iloc[[0, 4]]], ignore_index=True)
df.to_csv(os.path.join(FOLDER, "sales_raw.csv"), index=False)

print("Missing values:\n", df.isna().sum(), sep="")
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

# Data alignment: prices are sorted differently, but pandas matches by Order_ID
df = df.set_index("Order_ID")
units = df["Units_Sold"]
prices = df["Unit_Price"].sort_values()
df["Total_Sales"] = units * prices

print("\nNorth region orders (loc):")
print(df.loc[df["Region"] == "North", ["Product", "Units_Sold", "Total_Sales"]])
print("\nFirst 5 rows, first 4 columns (iloc):")
print(df.iloc[:5, :4])

for column in ("Region", "Category"):
    print(f"\nSummary by {column}:")
    print(df.groupby(column)["Total_Sales"].agg(["sum", "mean", "count"]).round(2))

print("\nDescribe:")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))
df.to_csv(os.path.join(FOLDER, "sales_clean.csv"))
