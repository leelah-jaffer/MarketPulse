
from io import BytesIO

import pandas as pd

from src.analytics.analytics import (
    calculate_sales_metrics,
    calculate_product_performance,
    calculate_monthly_sales
)


def generate_sales_report(
    cleaned_data: pd.DataFrame,
    forecast_data: pd.DataFrame
) -> BytesIO:
    """
    Creates an Excel report containing the main sales results
    and forecast so the business can keep a copy of its analysis.
    """

    # Calculate the main results using the cleaned sales records.
    metrics = calculate_sales_metrics(cleaned_data)
    product_performance = calculate_product_performance(cleaned_data)
    monthly_sales = calculate_monthly_sales(cleaned_data)

    summary = pd.DataFrame([
        {"Metric": "Total Revenue (R)", "Value": metrics["total_revenue"]},
        {"Metric": "Units Sold", "Value": metrics["total_units_sold"]},
        {"Metric": "Transactions", "Value": metrics["total_transactions"]},
        {"Metric": "Average Sale Value (R)", "Value": metrics["average_sale_value"]}
    ])

    # Keep all report sheets together in one downloadable workbook.
    report_file = BytesIO()

    with pd.ExcelWriter(report_file, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="Sales Summary", index=False)
        product_performance.to_excel(
            writer, sheet_name="Product Performance", index=False
        )
        monthly_sales.to_excel(
            writer, sheet_name="Monthly Sales", index=False
        )
        forecast_data.to_excel(
            writer, sheet_name="Sales Forecast", index=False
        )
        cleaned_data.to_excel(
            writer, sheet_name="Cleaned Sales Data", index=False
        )

    report_file.seek(0)

    return report_file
