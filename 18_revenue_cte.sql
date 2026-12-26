WITH Revenue_Analysis AS (
    SELECT
        Financial_Year,
        Revenue,
        Profit_After_Tax,
        ROUND((Profit_After_Tax / Revenue) * 100, 2)
            AS Net_Profit_Margin
    FROM Income_Statement
)
SELECT *
FROM Revenue_Analysis
WHERE Net_Profit_Margin < 25
ORDER BY Financial_Year;