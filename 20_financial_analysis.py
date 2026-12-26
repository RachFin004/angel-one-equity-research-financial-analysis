import sqlite3
import pandas as pd

# Connect to the existing Angel One database
connection = sqlite3.connect("angelone.db")

# Load Income Statement data into Pandas
query = "SELECT * FROM Income_Statement"

df = pd.read_sql_query(query, connection)

# Display the financial data
print(df)
# Calculate Net Profit Margin
df["Net_Profit_Margin"] = (
    df["Profit_After_Tax"] / df["Revenue"]
) * 100

# Round the result to 2 decimal places
df["Net_Profit_Margin"] = df["Net_Profit_Margin"].round(2)

# Display the profitability analysis
print("\nAngel One - Net Profit Margin Analysis")
print(df[["Financial_Year", "Revenue", "Profit_After_Tax",
          "Net_Profit_Margin"]])
# Calculate previous year's revenue
df["Previous_Year_Revenue"] = df["Revenue"].shift(1)

# Calculate revenue growth percentage
df["Revenue_Growth"] = (
    (df["Revenue"] - df["Previous_Year_Revenue"])
    / df["Previous_Year_Revenue"]
) * 100

df["Revenue_Growth"] = df["Revenue_Growth"].round(2)

# Display revenue growth analysis
print("\nAngel One - Revenue Growth Analysis")
print(df[["Financial_Year", "Revenue", "Previous_Year_Revenue",
          "Revenue_Growth"]])
# Calculate previous year's PAT
df["Previous_Year_PAT"] = df["Profit_After_Tax"].shift(1)

# Calculate PAT growth percentage
df["PAT_Growth"] = (
    (df["Profit_After_Tax"] - df["Previous_Year_PAT"])
    / df["Previous_Year_PAT"]
) * 100

df["PAT_Growth"] = df["PAT_Growth"].round(2)

print("\nAngel One - Profit Growth Analysis")
print(df[["Financial_Year", "Profit_After_Tax", "PAT_Growth"]])
# Calculate Cost-to-Income Ratio
df["Cost_To_Income"] = (
    df["Total_Expenses"] / df["Total_Income"]
) * 100

df["Cost_To_Income"] = df["Cost_To_Income"].round(2)

print("\nAngel One - Cost-to-Income Analysis")
print(df[["Financial_Year", "Total_Expenses",
          "Total_Income", "Cost_To_Income"]])
import matplotlib.pyplot as plt

plt.figure(figsize=(9, 5))

plt.plot(
    df["Financial_Year"],
    df["Revenue"],
    marker="o",
    label="Revenue"
)

plt.title("Angel One - Revenue Trend (FY2022-FY2026)")
plt.xlabel("Financial Year")
plt.ylabel("Revenue (₹ Million)")

plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.show()
plt.figure(figsize=(9, 5))

plt.plot(
    df["Financial_Year"],
    df["Profit_After_Tax"],
    marker="o",
    label="Profit After Tax"
)

plt.title("Angel One - Profit After Tax Trend")
plt.xlabel("Financial Year")
plt.ylabel("PAT (₹ Million)")

plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.show()
plt.figure(figsize=(9, 5))

plt.plot(
    df["Financial_Year"],
    df["Net_Profit_Margin"],
    marker="o",
    label="Net Profit Margin"
)

plt.title("Angel One - Net Profit Margin Trend")
plt.xlabel("Financial Year")
plt.ylabel("Net Profit Margin (%)")

plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.show()
# Data Quality Checks

print("\n--- DATA QUALITY REPORT ---")

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Check data types
print("\nData Types:")
print(df.dtypes)

# Check basic statistical summary
print("\nStatistical Summary:")
print(df.describe())
print("PYTHON SCRIPT REACHED THE END")
print("\nTEST: DATA VALIDATION STARTED")

print(df.isnull().sum())
print("Duplicate records:", df.duplicated().sum())

print("\nTEST COMPLETED")
# Financial Analysis Summary

print("\n--- ANGEL ONE FINANCIAL ANALYSIS SUMMARY ---")

latest = df.iloc[-1]
previous = df.iloc[-2]

print("\nLatest Financial Year:", latest["Financial_Year"])

print("Revenue:", latest["Revenue"], "₹ Million")
print("Revenue Growth:", latest["Revenue_Growth"], "%")

print("Profit After Tax:", latest["Profit_After_Tax"], "₹ Million")
print("PAT Growth:", latest["PAT_Growth"], "%")

print("Net Profit Margin:", latest["Net_Profit_Margin"], "%")
print("Cost-to-Income Ratio:", latest["Cost_To_Income"], "%")

print("\n--- YEAR-ON-YEAR PERFORMANCE ---")
print("Revenue Change:", round(latest["Revenue"] - previous["Revenue"], 2), "₹ Million")
print("PAT Change:", round(latest["Profit_After_Tax"] - previous["Profit_After_Tax"], 2), "₹ Million")
# Close the database connection
connection.close()