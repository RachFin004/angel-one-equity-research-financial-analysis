
SELECT

    COUNT(*) AS Number_Of_Years,

    ROUND(SUM(Revenue), 2) AS Total_Revenue,

    ROUND(AVG(Revenue), 2) AS Average_Revenue,

    ROUND(MAX(Revenue), 2) AS Highest_Revenue,

    ROUND(MIN(Revenue), 2) AS Lowest_Revenue,

    ROUND(SUM(Profit_After_Tax), 2) AS Total_PAT,

    ROUND(AVG(Profit_After_Tax), 2) AS Average_PAT,

    ROUND(MAX(Profit_After_Tax), 2) AS Highest_PAT,

    ROUND(MIN(Profit_After_Tax), 2) AS Lowest_PAT

FROM Income_Statement;
