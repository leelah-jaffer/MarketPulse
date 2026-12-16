import sys
from pathlib import Path

# Add the main project folder so the dashboard can access our src modules.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import pandas as pd
import plotly.express as px

from src.reporting.reports import generate_sales_report
from src.forecasting.forecasting import forecast_sales
from src.data_processing.cleaning import clean_sales_data
from src.analytics.analytics import (
    calculate_sales_metrics,
    calculate_product_performance,
    calculate_monthly_sales
)


# Set up the dashboard page and its browser tab.
st.set_page_config(
    page_title="MarketPulse | Sales Dashboard",
    page_icon="📊",
    layout="wide"
)


# Keep the dashboard title and introduction together.
st.title("📊 MarketPulse")
st.subheader("Smart Business Intelligence & Sales Analytics")
st.write(
    "Upload your sales data to explore business performance, "
    "identify top-performing products and track monthly revenue."
)


# Explain which columns are required before users upload their files.
st.info(
    "Your file should contain: date, product, quantity and unit_price. "
    "CSV and Excel files are supported."
)


# Allow users to upload their sales records.
uploaded_file = st.file_uploader(
    "Upload your sales file",
    type=["csv", "xlsx"]
)


if uploaded_file is not None:

    try:
        # Read the uploaded file according to its format.
        if uploaded_file.name.endswith(".csv"):
            raw_data = pd.read_csv(uploaded_file)
        else:
            raw_data = pd.read_excel(uploaded_file)

        # Clean the data before calculating any business metrics.
        cleaned_data = clean_sales_data(raw_data)

        st.success(
            f"Successfully processed {len(cleaned_data)} sales records."
        )

        # Calculate the main figures used in the dashboard.
        metrics = calculate_sales_metrics(cleaned_data)

        st.header("Sales Overview")

        # Display the key business figures in separate dashboard cards.
        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Revenue",
            f"R {metrics['total_revenue']:,.2f}"
        )

        col2.metric(
            "Units Sold",
            f"{metrics['total_units_sold']:,}"
        )

        col3.metric(
            "Transactions",
            f"{metrics['total_transactions']:,}"
        )

        col4.metric(
            "Average Sale Value",
            f"R {metrics['average_sale_value']:,.2f}"
        )

        st.divider()

        # Show which products contribute the most to business revenue.
        st.header("Product Performance")

        product_performance = calculate_product_performance(cleaned_data)

        product_chart = px.bar(
            product_performance,
            x="product",
            y="total_revenue",
            title="Revenue by Product",
            labels={
                "product": "Product",
                "total_revenue": "Revenue (R)"
            },
            color="total_revenue",
            color_continuous_scale="Greens"
        )

        st.plotly_chart(product_chart, width="stretch")

        # Compare revenue across different months.
        st.header("Monthly Sales Trends")

        monthly_sales = calculate_monthly_sales(cleaned_data)

        monthly_chart = px.line(
            monthly_sales,
            x="month",
            y="revenue",
            title="Monthly Revenue",
            labels={
                "month": "Month",
                "revenue": "Revenue (R)"
            },
            markers=True
        )

        st.plotly_chart(monthly_chart,width="stretch")


        st.divider()

        # Allow users to choose how many months they want to forecast.
        st.header("Sales Revenue Forecast")
        st.write(
            "Use historical sales patterns to estimate future monthly revenue."
        )

        forecast_periods = st.selectbox(
            "Forecast period",
            options=[1, 2, 3, 6, 12],
            index=2,
            format_func=lambda months: f"{months} month(s)"
        )

        # Generate predictions using the trained forecasting model.
        forecast_data = forecast_sales(
            cleaned_data,
            periods=forecast_periods
        )

        st.success("Sales forecast generated successfully.")

        # Display the estimated revenue for each upcoming month.
        forecast_chart = px.line(
            forecast_data,
            x="month",
            y="predicted_revenue",
            title="Predicted Monthly Revenue",
            labels={
                "month": "Future Month",
                "predicted_revenue": "Predicted Revenue (R)"
            },
            markers=True
        )

        st.plotly_chart(
            forecast_chart,
            width="stretch"
        )

        # Display the forecast figures in a table as well.
        st.dataframe(
            forecast_data,
            width="stretch"
        )

        st.divider()

        # Create an Excel workbook with the complete sales analysis.
        excel_report = generate_sales_report(
            cleaned_data,
            forecast_data
        )

        st.subheader("Download Your Business Report")
        st.write(
            "Export your sales summary, product performance, "
            "monthly sales, forecast and cleaned data."
        )

        st.download_button(
            label="Download Excel Report",
            data=excel_report,
            file_name="MarketPulse_Sales_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )



        



        # Give users access to the cleaned records behind the calculations.
        st.header("Cleaned Sales Data")

        st.dataframe(cleaned_data, width="stretch")

        # Let users download the cleaned dataset for future use.
        csv_data = cleaned_data.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Cleaned Sales Data",
            data=csv_data,
            file_name="marketpulse_cleaned_sales.csv",
            mime="text/csv"
        )

    except Exception as error:
        # Show a helpful message instead of allowing the dashboard to crash.
        st.error(f"Unable to process this file: {error}")

else:
    # Keep the dashboard welcoming before a file has been uploaded.
    st.info("Upload a sales file above to get started with MarketPulse.")
