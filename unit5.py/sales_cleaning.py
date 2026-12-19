# Name: Your Name | Roll No: 001 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

raw_data = [
    {"Order_ID": 1001, "Date": "2026-01-03", "Region": "North", "Category": "Electronics",
     "Product": "Headphones", "Units_Sold": 2,      "Unit_Price": 1500},
    {"Order_ID": 1002, "Date": "2026-01-05", "Region": "South", "Category": "Stationery",
     "Product": "Notebook",   "Units_Sold": np.nan, "Unit_Price": 60},
    {"Order_ID": 1003, "Date": "2026-01-08", "Region": "East",  "Category": "Home",
     "Product": "Water Bottle", "Units_Sold": 3,    "Unit_Price": 350},
    {"Order_ID": 1004, "Date": "2026-01-10", "Region": None,    "Category": "Electronics",
     "Product": "USB Cable",  "Units_Sold": 5,      "Unit_Price": 250},
    {"Order_ID": 1005, "Date": "2026-01-12", "Region": "North", "Category": "Stationery",
     "Product": "Pen Pack",   "Units_Sold": 4,      "Unit_Price": np.nan},
    {"Order_ID": 1006, "Date": "2026-01-14", "Region": "West",  "Category": "Home",
     "Product": "Lamp",       "Units_Sold": 1,      "Unit_Price": 900},
    {"Order_ID": 1007, "Date": "2026-01-15", "Region": "South", "Category": "Electronics",
     "Product": "Keyboard",   "Units_Sold": 2,      "Unit_Price": 700},
    {"Order_ID": 1008, "Date": "2026-01-17", "Region": "East",  "Category": None,
     "Product": "Notebook",   "Units_Sold": 10,     "Unit_Price": 60},
    {"Order_ID": 1009, "Date": "2026-01-19", "Region": "North", "Category": "Home",
     "Product": "Lamp",       "Units_Sold": np.nan, "Unit_Price": 900},
    {"Order_ID": 1010, "Date": "2026-01-20", "Region": "West",  "Category": "Electronics",
     "Product": "Mouse",      "Units_Sold": 6,      "Unit_Price": 400},
    {"Order_ID": 1011, "Date": "2026-01-22", "Region": "South", "Category": "Stationery",
     "Product": "Pen Pack",   "Units_Sold": 8,      "Unit_Price": 120},
    {"Order_ID": 1012, "Date": "2026-01-24", "Region": "East",  "Category": "Electronics",
     "Product": "Headphones", "Units_Sold": 1,      "Unit_Price": 1500},
    {"Order_ID": 1013, "Date": "2026-01-25", "Region": "North", "Category": "Home",
     "Product": "Water Bottle", "Units_Sold": 4,    "Unit_Price": np.nan},
    {"Order_ID": 1014, "Date": "2026-01-27", "Region": "West",  "Category": "Stationery",
     "Product": "Notebook",   "Units_Sold": 7,      "Unit_Price": 60},
    {"Order_ID": 1015, "Date": "2026-01-29", "Region": "South", "Category": "Home",
     "Product": "Lamp",       "Units_Sold": 2,      "Unit_Price": 900},
]

df = pd.DataFrame(raw_data)
# Intentionally add 2 duplicate rows
df = pd.concat([df, df.iloc[[0, 5]]], ignore_index=True)

print("Original shape:", df.shape)
print("Missing values:\n", df.isna().sum())

# 1. Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)
print("\nAfter removing duplicates:", df.shape)

# 2. Impute missing values: median for numbers, mode for text
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

# 3. Total_Sales via Series arithmetic and index alignment
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price
aligned_check = units.align(price, join="inner")          # alignment demo
print("\nAligned series length:", len(aligned_check[0]))

# 4. Indexing with loc / iloc
print("\nFirst 3 rows (iloc):\n", df.iloc[:3])
print("\nNorth region rows (loc):\n", df.loc[df["Region"] == "North", ["Order_ID", "Total_Sales"]])

# 5. Grouped summaries
print("\nGroupby Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGroupby Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

# 6. Overall descriptive statistics
print("\nDescribe:\n", df["Total_Sales"].describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")