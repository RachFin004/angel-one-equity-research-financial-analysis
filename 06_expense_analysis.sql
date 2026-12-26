
SELECT
    Financial_Year,
    Total_Income,
    Total_Expenses,

    LAG(Total_Expenses) OVER (
        ORDER BY Financial_Year
    ) AS Previous_Year_Expenses,

    ROUND(
        (
            (Total_Expenses - LAG(Total_Expenses) OVER (
                ORDER BY Financial_Year
            ))
            / LAG(Total_Expenses) OVER (
                ORDER BY Financial_Year
            )
        ) * 100,
        2
    ) AS Expense_Growth_Percentage,

    ROUND(
        (Total_Expenses / Total_Income) * 100,
        2
    ) AS Cost_To_Income_Percentage

FROM Income_Statement
ORDER BY Financial_Year;
