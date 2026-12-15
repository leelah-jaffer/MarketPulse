
import pandas as pd


# These are the columns every sales file needs before it can be analysed.
REQUIRED_COLUMNS = [
    "date",
    "product",
    "quantity",
    "unit_price"
]


def validate_sales_data(df: pd.DataFrame) -> None:
    """
    Checks whether the uploaded sales data is complete and suitable
    for analysis. If something is wrong, a clear error message is returned.
    """

    # There is nothing to validate if the uploaded file has no records.
    if df.empty:
        raise ValueError("The sales dataset is empty.")

    # Check that the file contains all the information MarketPulse needs.
    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {', '.join(missing_columns)}"
        )

    # Missing information could affect the accuracy of the analysis.
    if df[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("The dataset contains missing values.")

    # Quantity and price must be numeric so sales calculations work correctly.
    if not pd.api.types.is_numeric_dtype(df["quantity"]):
        raise ValueError("Quantity must contain numeric values.")

    if not pd.api.types.is_numeric_dtype(df["unit_price"]):
        raise ValueError("Unit price must contain numeric values.")

    # Sales quantities and prices must be greater than zero.
    if (df["quantity"] <= 0).any():
        raise ValueError("Quantity must be greater than zero.")

    if (df["unit_price"] <= 0).any():
        raise ValueError("Unit price must be greater than zero.")

    # Prevent records with blank product names from entering the analysis.
    if df["product"].astype(str).str.strip().eq("").any():
        raise ValueError("Product names cannot be empty.")

    # Dates must already be converted into a datetime format.
    if not pd.api.types.is_datetime64_any_dtype(df["date"]):
        raise ValueError("Date must be in a valid datetime format.")
