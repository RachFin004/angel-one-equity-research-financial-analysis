
SELECT
    Financial_Year,
    Revenue,

    LAG(Revenue) OVER (
        ORDER BY Financial_Year
    ) AS Previous_Year_Revenue,

    ROUND(
        (
            (Revenue - LAG(Revenue) OVER (
                ORDER BY Financial_Year
            ))
            / LAG(Revenue) OVER (
                ORDER BY Financial_Year
            )
        ) * 100,
        2
    ) AS Revenue_Growth_Percentage

FROM Income_Statement
ORDER BY Financial_Year;
