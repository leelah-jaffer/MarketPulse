# MarketPulse – Technical Decisions

## 1. Project Overview

When developing MarketPulse, I wanted to create a practical business intelligence application that could help small businesses understand their sales data. I chose Python because it offers useful libraries for data analysis, machine learning and application development.

I also decided to use Streamlit because it allowed me to build an interactive dashboard without needing to develop a separate frontend.

## 2. Technologies and Tools

I used the following technologies to develop MarketPulse:

- **Python:** The main programming language used throughout the project.
- **Pandas:** Used to read, clean, organise and analyse sales data.
- **NumPy:** Used for numerical operations.
- **Scikit-learn:** Used to build the sales forecasting model.
- **Streamlit:** Used to create the interactive dashboard.
- **Plotly:** Used to display sales information through interactive charts.
- **OpenPyXL:** Used to support Excel report generation.
- **Pytest:** Used to test the application's functionality.
- **Git and GitHub:** Used for version control and maintaining the project repository.

## 3. Project Structure

I separated the application into different modules rather than placing all the code in one file. This makes the project easier to understand, maintain and expand.

The main folders have the following responsibilities:

- `dashboard/` contains the Streamlit application.
- `data/` stores the sample sales data and processed data.
- `src/data_processing/` handles data validation and cleaning.
- `src/analytics/` contains the sales calculations and analysis.
- `src/forecasting/` contains the machine learning forecasting functionality.
- `src/reporting/` handles Excel report generation.
- `tests/` contains automated tests.
- `docs/` stores project documentation and screenshots.

## 4. Data Validation and Cleaning

I decided to separate data validation from data cleaning because both processes serve different purposes.

Validation checks whether the uploaded dataset contains the required columns and valid values. Cleaning prepares the data for analysis by standardising column names, converting data types, removing invalid records and eliminating duplicates.

This helps prevent incorrect or incomplete data from affecting the results displayed in the dashboard.

## 5. Sales Analytics

I used Pandas to calculate important business metrics, including:

- Total revenue.
- Total units sold.
- Number of transactions.
- Average sale value.
- Product performance.
- Monthly revenue.

I chose these metrics because they provide a straightforward overview of business performance and help users identify sales trends.

## 6. Machine Learning Forecasting

I implemented a Linear Regression model using Scikit-learn to estimate future monthly revenue based on historical sales data.

I chose Linear Regression because it is a straightforward model that works well for demonstrating basic trend-based forecasting.

The model uses historical monthly revenue to identify a trend and generate predictions for upcoming months. I also included validation to prevent forecasting when insufficient historical data is available.

The current model is intended as a basic forecasting feature rather than a fully developed business prediction system. It does not currently account for seasonal patterns or external business factors.

## 7. Excel Reporting

I decided to use OpenPyXL through Pandas' ExcelWriter functionality to generate downloadable Excel reports.

The reports are created in memory using BytesIO, so users can download their results without needing the application to save a separate report file to the computer.

Each workbook contains five worksheets:

- Sales Summary
- Product Performance
- Monthly Sales
- Sales Forecast
- Cleaned Sales Data

## 8. Testing and Error Handling

I used Pytest to create automated tests for the main functionality of the application. These tests help check that data validation, cleaning, analytics, forecasting and report generation work as expected.

I also included exception handling in the dashboard so that users receive understandable error messages when uploaded data cannot be processed.

## 9. Interface Design

I chose a dark green colour scheme with light text to give MarketPulse a consistent and professional appearance.

I also used Streamlit's layout components to organise the dashboard into sections, making the sales metrics, charts, forecasts and download options easier to navigate.

## 10. Future Improvements

There are several areas I would like to improve if I continue developing MarketPulse:

- Add more advanced forecasting models.
- Include seasonal trend analysis.
- Allow users to save and compare previous reports.
- Add more filtering options for sales analysis.
- Improve the dashboard with additional business performance indicators.

Overall, I made these technical decisions to keep MarketPulse organised, practical and manageable while gaining experience with data processing, machine learning, dashboard development and software testing.