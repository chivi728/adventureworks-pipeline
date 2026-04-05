SELECT
    YEAR(OrderDate)  AS year,
    MONTH(OrderDate) AS month,
    COUNT(SalesOrderID)   AS order_count,
    SUM(TotalDue)         AS total_revenue
FROM Sales.SalesOrderHeader
WHERE OrderDate >= DATEADD(YEAR, -2, (SELECT MAX(OrderDate) FROM Sales.SalesOrderHeader))
GROUP BY YEAR(OrderDate), MONTH(OrderDate)
ORDER BY year, month