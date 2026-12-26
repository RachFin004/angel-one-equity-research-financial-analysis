
SELECT name
FROM sqlite_master
WHERE type = 'table';CREATE TABLE Income_Statement (
    Financial_Year TEXT PRIMARY KEY,
    Revenue REAL,
    Total_Income REAL,
    Total_Expenses REAL,
    Profit_After_Tax REAL
);


