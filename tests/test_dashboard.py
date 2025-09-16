import dash
import dash
from dash import dcc, html
import dash_bootstrap_components as dbc


def test_dashboard_is_dash_instance(dashboard_app):
    """Verifica que la app sea una instancia de Dash."""
    assert isinstance(dashboard_app, dash.Dash)


def test_dashboard_has_layout(dashboard_app):
    """Verifica que el layout existe y contiene un título H1."""
    layout = dashboard_app.layout
    assert isinstance(layout, dbc.Container)

    # Recolectar todos los H1 en el layout
    h1_elements = []

    def find_h1(children):
        if isinstance(children, list):
            for c in children:
                find_h1(c)
        elif isinstance(children, html.H1):
            h1_elements.append(children)
        elif hasattr(children, "children"):
            find_h1(children.children)

    find_h1(layout.children)

    assert len(h1_elements) > 0
    assert any("Northwind Dashboard" in str(h.children) for h in h1_elements)


def test_dashboard_contains_graphs(dashboard_app):
    """Verifica que hay gráficos en el dashboard y con los títulos esperados."""
    layout = dashboard_app.layout

    graphs = []

    def find_graphs(children):
        if isinstance(children, list):
            for c in children:
                find_graphs(c)
        elif isinstance(children, dcc.Graph):
            graphs.append(children)
        elif hasattr(children, "children"):
            find_graphs(children.children)

    find_graphs(layout.children)

    assert len(graphs) >= 3
    titles = [g.figure.layout.title.text for g in graphs]
    assert "Ventas por Categoría (Northwind)" in titles
    assert "Ventas por Empleado (Northwind)" in titles
    assert "Clientes por País (Northwind)" in titles
