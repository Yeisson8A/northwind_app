import plotly.graph_objects as go
from app.plots import (
    sales_by_category_chart,
    sales_by_employee_chart,
    customers_by_country_chart,
)


def test_sales_by_category_chart_returns_figure(sample_sales_by_category_df):
    fig = sales_by_category_chart(sample_sales_by_category_df)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) > 0
    assert fig.layout.title.text == "Ventas por Categoría (Northwind)"


def test_sales_by_employee_chart_returns_figure(sample_sales_by_employee_df):
    fig = sales_by_employee_chart(sample_sales_by_employee_df)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) > 0
    assert fig.layout.title.text == "Ventas por Empleado (Northwind)"


def test_customers_by_country_chart_returns_figure(sample_customers_by_country_df):
    fig = customers_by_country_chart(sample_customers_by_country_df)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) > 0
    assert fig.layout.title.text == "Clientes por País (Northwind)"
