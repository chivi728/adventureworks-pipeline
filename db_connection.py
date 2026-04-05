import pyodbc

def get_connection():
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost,1433;"
        "DATABASE=AdventureWorks2022;"
        "UID=SA;"
        "PWD=Estepa1982;"
        "TrustServerCertificate=yes;"  # required for local Docker
    )
    return conn

if __name__ == "__main__":
    conn = get_connection()
    print("Connected successfully!")
    conn.close()