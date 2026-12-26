
SELECT
    Financial_Year,
    Revenue,
    Profit_After_Tax,

    LAG(Profit_After_Tax) OVER (
        ORDER BY Financial_Year
    ) AS Previous_Year_PAT,

    ROUND(
        (
            (Profit_After_Tax - LAG(Profit_After_Tax) OVER (
                ORDER BY Financial_Year
            ))
            / LAG(Profit_After_Tax) OVER (
                ORDER BY Financial_Year
            )
        ) * 100,
        2
    ) AS PAT_Growth_Percentage,

    ROUND(
        (Profit_After_Tax / Revenue) * 100,
        2
    ) AS Net_Profit_Margin

FROM Income_Statement
ORDER BY Financial_Year;
