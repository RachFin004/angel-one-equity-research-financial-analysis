
import sqlite3
import pandas as pd

# Connect to the existing database
connection = sqlite3.connect("angelone.db")

# Export all three tables into one Excel workbook
with pd.ExcelWriter(
    "AngelOne_Financial_Data.xlsx",
    engine="openpyxl"
) as writer:

    income = pd.read_sql_query(
        "SELECT * FROM Income_Statement", connection
    )
    income.to_excel(writer, sheet_name="Income_Statement", index=False)

    balance = pd.read_sql_query(
        "SELECT * FROM Balance_Sheet", connection
    )
    balance.to_excel(writer, sheet_name="Balance_Sheet", index=False)

    cashflow = pd.read_sql_query(
        "SELECT * FROM Cash_Flow", connection
    )
    cashflow.to_excel(writer, sheet_name="Cash_Flow", index=False)

connection.close()

print("Financial data exported successfully!")
