# Name: Surya Pratap Singh
# Roll No: RU_25-10758
# Unit: 5
# Question No: 5.1
# Title: End-to-End Sales Data Cleaning & Aggregation

import os
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
nan = np.nan

# ---------- 1. Raw data with NaN values and 2 duplicate rows ----------
data = [
    [1001, "2026-01-05", "North", "Electronics", "Laptop", 3, 45000],
    [1002, "2026-01-07", "South", "Furniture", "Chair", 10, 2500],
    [1003, "2026-01-09", "East", "Electronics", "Mobile", nan, 18000],
    [1004, "2026-01-12", "West", "Clothing", "Jacket", 15, 1800],
    [1005, "2026-01-15", nan, "Electronics", "Tablet", 5, 22000],
    [1006, "2026-01-18", "North", "Furniture", "Table", 4, nan],
    [1007, "2026-01-21", "South", "Clothing", "Jeans", 25, 1200],
    [1008, "2026-01-24", "East", "Electronics", "Laptop", 2, 46000],
    [1009, "2026-01-27", "West", nan, "Sofa", 3, 15000],
    [1010, "2026-02-01", "North", "Clothing", "Shirt", 30, 900],
    [1011, "2026-02-04", "South", "Electronics", "Mobile", 8, 17500],
    [1012, "2026-02-08", "East", "Furniture", "Bed", 2, 21000],
    [1013, "2026-02-11", "West", "Clothing", "Jacket", nan, 1850],
    [1014, "2026-02-14", "North", "Electronics", "Tablet", 6, 21500],
    [1015, "2026-02-18", "South", "Furniture", "Chair", 12, 2600],
]
df = pd.DataFrame(data, columns=["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"])
df = pd.concat([df, df.iloc[[1, 6]]], ignore_index=True)       # add 2 duplicate rows

print("=== RAW DATA ===")
print(df, "\n")
print("Missing values per column:\n", df.isna().sum(), "\n")
print("Duplicate rows:", df.duplicated().sum(), "\n")

# ---------- 2. Cleaning ----------
df = df.drop_duplicates().reset_index(drop=True)
df["Date"] = pd.to_datetime(df["Date"])
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
df["Units_Sold"] = df["Units_Sold"].astype(int)

# ---------- 3. Series arithmetic & data alignment ----------
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]       # aligned on the index

s1 = pd.Series([100, 200, 300], index=["a", "b", "c"])
s2 = pd.Series([10, 20, 30], index=["b", "c", "d"])
print("=== DATA ALIGNMENT DEMO (s1 + s2, labels align automatically) ===")
print((s1 + s2).to_string(), "\n")
print("With fill_value=0:\n", s1.add(s2, fill_value=0).to_string(), "\n")

print("=== CLEANED DATA ===")
print(df, "\n")

# ---------- 4. loc / iloc ----------
print("=== loc: orders with Total_Sales > 100000 ===")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Region", "Product", "Total_Sales"]], "\n")
print("=== iloc: first 5 rows, first 4 columns ===")
print(df.iloc[:5, :4], "\n")

# ---------- 5. Grouped summaries ----------
print("=== Summary by Region ===")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]), "\n")
print("=== Summary by Category ===")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]), "\n")
print("=== describe() ===")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

df.to_csv(os.path.join(BASE, "sales_cleaned.csv"), index=False)
print("\nCleaned data saved to sales_cleaned.csv")
