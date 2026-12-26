
SELECT
    CASE
        WHEN Revenue > 40000 THEN 'High Revenue'
        WHEN Revenue >= 25000 THEN 'Moderate Revenue'
        ELSE 'Low Revenue'
    END AS Revenue_Category,

    COUNT(*) AS Number_Of_Years,

    ROUND(AVG(Revenue), 2) AS Average_Revenue,

    ROUND(SUM(Revenue), 2) AS Total_Revenue

FROM Income_Statement

GROUP BY Revenue_Category

ORDER BY Average_Revenue DESC;
