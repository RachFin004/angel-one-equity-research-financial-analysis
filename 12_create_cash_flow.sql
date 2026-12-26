CREATE TABLE IF NOT EXISTS Cash_Flow (
    Financial_Year TEXT PRIMARY KEY,
    Net_Cash_Operating REAL,
    Net_Cash_Investing REAL,
    Net_Cash_Financing REAL,
    Net_Change_In_Cash REAL,
    Opening_Cash REAL,
    Closing_Cash REAL
);