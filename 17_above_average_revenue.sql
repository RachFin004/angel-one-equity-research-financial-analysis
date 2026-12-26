SELECT
    Financial_Year,
    Revenue
FROM Income_Statement
WHERE Revenue > (
    SELECT AVG(Revenue)
    FROM Income_Statement
)
ORDER BY Revenue DESC;