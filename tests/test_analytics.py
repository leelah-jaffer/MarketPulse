
import pandas as pd

from src.analytics.analytics import (
    calculate_sales_metrics,
    calculate_product_performance,
    calculate_monthly_sales
)


# A small sample dataset used to check the analytics calculations.
def sample_sales_data():
    return pd.DataFrame({
        "date": pd.to_datetime([
            "2026-01-05",
            "2026-01-10",
            "2026-02-03"
        ]),
        "product": ["Coffee", "Tea", "Coffee"],
        "quantity": [2, 3, 4],
        "unit_price": [25.00, 15.00, 25.00]
    })


# Checks that the main sales figures are calculated correctly.
def test_calculate_sales_metrics():
    df = sample_sales_data()

    result = calculate_sales_metrics(df)

    assert result["total_revenue"] == 195.00
    assert result["total_units_sold"] == 9
    assert result["total_transactions"] == 3
    assert result["average_sale_value"] == 65.00


# Checks that products are ranked by their total revenue.
def test_calculate_product_performance():
    df = sample_sales_data()

    result = calculate_product_performance(df)

    assert result.iloc[0]["product"] == "Coffee"
    assert result.iloc[0]["total_revenue"] == 150.00


# Checks that sales revenue is grouped correctly by month.
def test_calculate_monthly_sales():
    df = sample_sales_data()

    result = calculate_monthly_sales(df)

    assert len(result) == 2
    assert result.iloc[0]["month"] == "2026-01"
    assert result.iloc[0]["revenue"] == 95.00
    assert result.iloc[1]["revenue"] == 100.00
