SELECT
    st.Name        AS territory,
    st.CountryRegionCode AS country,
    COUNT(soh.SalesOrderID)  AS order_count,
    SUM(soh.TotalDue)        AS total_revenue
FROM Sales.SalesOrderHeader soh
JOIN Sales.SalesTerritory st ON soh.TerritoryID = st.TerritoryID
WHERE soh.OrderDate >= DATEADD(YEAR, -2, (SELECT MAX(OrderDate) FROM Sales.SalesOrderHeader))
GROUP BY st.Name, st.CountryRegionCode
ORDER BY total_revenue DESC