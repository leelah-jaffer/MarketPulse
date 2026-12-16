
import pandas as pd

from src.reporting.reports import generate_sales_report


def create_sample_data():
    """Creates a small sales dataset for testing report generation."""

    sales_data = pd.DataFrame({
        "date": pd.to_datetime([
            "2026-01-05",
            "2026-02-10"
        ]),
        "product": ["Coffee", "Tea"],
        "quantity": [10, 5],
        "unit_price": [25.00, 20.00]
    })

    forecast_data = pd.DataFrame({
        "month": ["2026-03", "2026-04"],
        "predicted_revenue": [350.00, 400.00]
    })

    return sales_data, forecast_data


def test_generate_sales_report():
    """Checks that the Excel report contains all five worksheets."""

    sales_data, forecast_data = create_sample_data()

    report = generate_sales_report(sales_data, forecast_data)

    excel_file = pd.ExcelFile(report)

    expected_sheets = [
        "Sales Summary",
        "Product Performance",
        "Monthly Sales",
        "Sales Forecast",
        "Cleaned Sales Data"
    ]

    assert excel_file.sheet_names == expected_sheets


def test_sales_summary_values():
    """Checks that the report contains the correct sales figures."""

    sales_data, forecast_data = create_sample_data()

    report = generate_sales_report(sales_data, forecast_data)

    summary = pd.read_excel(report, sheet_name="Sales Summary")

    assert summary.loc[0, "Value"] == 350.00
    assert summary.loc[1, "Value"] == 15
    assert summary.loc[2, "Value"] == 2
    assert summary.loc[3, "Value"] == 175.00
