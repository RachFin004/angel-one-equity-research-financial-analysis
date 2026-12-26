SELECT
    Financial_Year,
    Revenue,
    Profit_After_Tax,
    ROUND(
        (Profit_After_Tax / Revenue) * 100, 2
    ) AS Net_Profit_Margin,
    CASE
        WHEN (Profit_After_Tax / Revenue) * 100 >= 25
            THEN 'High Profitability'
        WHEN (Profit_After_Tax / Revenue) * 100 >= 20
            THEN 'Moderate Profitability'
        ELSE 'Low Profitability'
    END AS Profitability_Status
FROM Income_Statement
ORDER BY Financial_Year;