import pyodbc
import pandas as pd
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

def get_connection():
    """Devuelve la conexión a SQL Server (Northwind)."""
    server = os.getenv("SERVER")
    database = os.getenv("DATABASE")

    conn_str = (
        f'DRIVER={{ODBC Driver 17 for SQL Server}};'
        f'SERVER={server};'
        f'DATABASE={database};'
        f'Trusted_Connection=yes;'
    )
    conn = pyodbc.connect(conn_str)
    return conn


def get_sales_by_category():
    """Consulta ventas agrupadas por categoría."""
    query = """
    SELECT c.CategoryName, SUM(od.UnitPrice * od.Quantity) AS TotalSales
    FROM [Order Details] od
    JOIN Products p ON od.ProductID = p.ProductID
    JOIN Categories c ON p.CategoryID = c.CategoryID
    GROUP BY c.CategoryName
    ORDER BY TotalSales DESC
    """
    with get_connection() as conn:
        df = pd.read_sql(query, conn)
    return df


def get_sales_by_employee():
    """Consulta ventas por empleado."""
    query = """
    SELECT e.FirstName + ' ' + e.LastName AS EmployeeName,
           SUM(od.UnitPrice * od.Quantity) AS TotalSales
    FROM [Order Details] od
    JOIN Orders o ON od.OrderID = o.OrderID
    JOIN Employees e ON o.EmployeeID = e.EmployeeID
    GROUP BY e.FirstName, e.LastName
    ORDER BY TotalSales DESC
    """
    with get_connection() as conn:
        df = pd.read_sql(query, conn)
    return df


def get_customers_by_country():
    """Consulta número de clientes por país."""
    query = """
    SELECT Country, COUNT(CustomerID) AS TotalCustomers
    FROM Customers
    GROUP BY Country
    ORDER BY TotalCustomers DESC
    """
    with get_connection() as conn:
        df = pd.read_sql(query, conn)
    return df
