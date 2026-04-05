# AdventureWorks Sales Pipeline 🚀

A Python ETL pipeline that extracts sales data from a SQL Server database (AdventureWorks 2022), transforms it with Pandas, and generates a visual dashboard using Matplotlib and Seaborn.

---

## 📊 Dashboard Output

| Monthly Revenue | Sales by Region |
|---|---|
| Line chart showing revenue trend over the last 2 years | Bar chart ranking territories by total revenue |

---

## 🛠️ Tech Stack

- **Database:** SQL Server 2022 (Docker) + AdventureWorks 2022
- **Python:** pyodbc, pandas, SQLAlchemy, matplotlib, seaborn
- **Environment:** WSL Ubuntu, VS Code, Azure Data Studio

---

## 📁 Project Structure

```
adventureworks_pipeline/
│
├── db_connection.py        # SQL Server connection
├── pipeline.py             # Extract, transform, load (ETL)
├── dashboard.py            # Chart generation
│
├── queries/
│   ├── monthly_revenue.sql # Monthly revenue aggregation
│   └── sales_by_region.sql # Revenue by sales territory
│
├── output/                 # Generated CSVs and charts
├── requirements.txt
└── README.md
```

---

## ⚙️ How It Works

### 1. Extract
Connects to SQL Server and runs two queries against `Sales.SalesOrderHeader`, `Sales.SalesOrderDetail`, and `Sales.SalesTerritory`, filtering the **last 2 years** of data.

### 2. Transform
- Builds a `period` column (YYYY-MM) for time series sorting
- Rounds revenue figures
- Sorts and resets indexes for clean output

### 3. Load
Saves transformed data to CSV files in the `output/` folder and generates PNG dashboard charts.

---

## 🚀 Getting Started

### Prerequisites
- Docker Desktop
- Python 3.12+
- ODBC Driver 18 for SQL Server
- AdventureWorks 2022 database restored in SQL Server

### 1. Start SQL Server in Docker
```bash
docker run -e "ACCEPT_EULA=Y" -e "SA_PASSWORD=YourPassword123!" \
  -p 1433:1433 --name sql_server \
  -d mcr.microsoft.com/mssql/server:2022-latest
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure connection
Update `db_connection.py` with your server credentials:
```python
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost,1433;"
    "DATABASE=AdventureWorks2022;"
    "UID=sa;"
    "PWD=YourPassword123!;"
    "TrustServerCertificate=yes;"
)
```

### 4. Run the pipeline
```bash
python3 pipeline.py
```

### 5. Generate the dashboard
```bash
python3 dashboard.py
```

---

## 📈 Sample Queries

**Monthly Revenue**
```sql
SELECT
    YEAR(OrderDate)  AS year,
    MONTH(OrderDate) AS month,
    COUNT(SalesOrderID)   AS order_count,
    SUM(TotalDue)         AS total_revenue
FROM Sales.SalesOrderHeader
WHERE OrderDate >= DATEADD(YEAR, -2, (SELECT MAX(OrderDate) FROM Sales.SalesOrderHeader))
GROUP BY YEAR(OrderDate), MONTH(OrderDate)
ORDER BY year, month
```

---

## 🔒 Note on Credentials
Never commit credentials to GitHub. For production use, store them in a `.env` file and load with `python-dotenv`.

---

## 👤 Author
Jose Reina — Data Engineering Portfolio Project
