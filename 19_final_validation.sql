SELECT 'Income Statement' AS Table_Name, COUNT(*) AS Total_Records
FROM Income_Statement

UNION ALL

SELECT 'Balance Sheet', COUNT(*)
FROM Balance_Sheet

UNION ALL

SELECT 'Cash Flow', COUNT(*)
FROM Cash_Flow;