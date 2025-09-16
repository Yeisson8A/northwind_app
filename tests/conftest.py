import pytest
import pandas as pd
from app.dashboard import create_dashboard


@pytest.fixture
def sample_sales_by_category_df():
    return pd.DataFrame({
        "CategoryName": ["Beverages", "Condiments"],
        "TotalSales": [10000, 5000]
    })


@pytest.fixture
def sample_sales_by_employee_df():
    return pd.DataFrame({
        "EmployeeName": ["Nancy Davolio", "Andrew Fuller"],
        "TotalSales": [12000, 8000]
    })


@pytest.fixture
def sample_customers_by_country_df():
    return pd.DataFrame({
        "Country": ["USA", "Germany", "Brazil"],
        "TotalCustomers": [15, 10, 7]
    })

@pytest.fixture
def dashboard_app():
    """Fixture que crea la app de Dash."""
    return create_dashboard()