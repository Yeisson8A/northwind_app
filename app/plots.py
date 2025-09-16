import plotly.express as px


def sales_by_category_chart(df):
    fig = px.bar(
        df,
        x="CategoryName",
        y="TotalSales",
        title="Ventas por Categoría (Northwind)",
        labels={"CategoryName": "Categoría", "TotalSales": "Ventas"},
    )
    return fig


def sales_by_employee_chart(df):
    fig = px.bar(
        df,
        x="EmployeeName",
        y="TotalSales",
        title="Ventas por Empleado (Northwind)",
        labels={"EmployeeName": "Empleado", "TotalSales": "Ventas"},
    )
    return fig


def customers_by_country_chart(df):
    fig = px.pie(
        df,
        names="Country",
        values="TotalCustomers",
        title="Clientes por País (Northwind)"
    )
    return fig
