import pandas as pd
from db_connection import get_connection

conn = get_connection()

df = pd.read_sql("""
    SELECT TOP 10
        soh.SalesOrderID,
        soh.OrderDate,
        soh.TotalDue,
        c.AccountNumber
    FROM Sales.SalesOrderHeader soh
    JOIN Sales.Customer c ON soh.CustomerID = c.CustomerID
""", conn)

conn.close()
print(df)