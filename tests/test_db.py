import pandas as pd
from app.db import (
    get_sales_by_category,
    get_sales_by_employee,
    get_customers_by_country,
)


def test_get_sales_by_category_returns_dataframe():
    df = get_sales_by_category()
    assert isinstance(df, pd.DataFrame)
    assert "CategoryName" in df.columns
    assert "TotalSales" in df.columns
    assert not df.empty


def test_get_sales_by_employee_returns_dataframe():
    df = get_sales_by_employee()
    assert isinstance(df, pd.DataFrame)
    assert "EmployeeName" in df.columns
    assert "TotalSales" in df.columns
    assert not df.empty


def test_get_customers_by_country_returns_dataframe():
    df = get_customers_by_country()
    assert isinstance(df, pd.DataFrame)
    assert "Country" in df.columns
    assert "TotalCustomers" in df.columns
    assert not df.empty
