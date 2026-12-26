SELECT
    I.Financial_Year,
    I.Revenue,
    I.Profit_After_Tax,
    B.Total_Assets,
    B.Total_Equity,
    B.Total_Borrowings,
    C.Net_Cash_Operating,
    C.Net_Cash_Investing,
    C.Net_Cash_Financing
FROM Income_Statement I
INNER JOIN Balance_Sheet B
    ON I.Financial_Year = B.Financial_Year
INNER JOIN Cash_Flow C
    ON I.Financial_Year = C.Financial_Year
ORDER BY I.Financial_Year;