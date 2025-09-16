import dash
from dash import dcc, html
import dash_bootstrap_components as dbc

from app.db import (
    get_sales_by_category,
    get_sales_by_employee,
    get_customers_by_country,
)
from app.plots import (
    sales_by_category_chart,
    sales_by_employee_chart,
    customers_by_country_chart,
)


def create_dashboard():
    # Consultas a la base de datos
    df_category = get_sales_by_category()
    df_employee = get_sales_by_employee()
    df_customers = get_customers_by_country()

    # Gráficos
    fig_category = sales_by_category_chart(df_category)
    fig_employee = sales_by_employee_chart(df_employee)
    fig_customers = customers_by_country_chart(df_customers)

    # App Dash con Bootstrap
    app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
    app.title = "Northwind Dashboard"

    app.layout = dbc.Container(
        [
            dbc.Row(
                dbc.Col(html.H1("📊 Northwind Dashboard", className="text-center mb-4"),
                        width=12)
            ),

            dbc.Row(
                [
                    dbc.Col(dcc.Graph(figure=fig_category), md=6),
                    dbc.Col(dcc.Graph(figure=fig_employee), md=6),
                ]
            ),

            dbc.Row(
                [
                    dbc.Col(dcc.Graph(figure=fig_customers), md=12),
                ]
            ),
        ],
        fluid=True,
    )

    return app
