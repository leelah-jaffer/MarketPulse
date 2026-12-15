
import re
import pandas as pd

from src.data_processing.validation import validate_sales_data


def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Prepares sales data for analysis by standardising column names,
    correcting data formats and removing invalid or duplicate records.
    """

    # Work on a copy so the original uploaded data stays unchanged.
    cleaned_df = df.copy()

    if cleaned_df.empty:
        raise ValueError("Cannot clean an empty sales dataset.")

    # Standardise column names so different file formats use one naming style.
    cleaned_df.columns = [
        re.sub(r"[^a-z0-9]+", "_", str(column).strip().lower()).strip("_")
        for column in cleaned_df.columns
    ]

    # Make sure the file contains the information needed for analysis.
    required_columns = ["date", "product", "quantity", "unit_price"]
    missing_columns = [
        column for column in required_columns
        if column not in cleaned_df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {', '.join(missing_columns)}"
        )

    # Convert dates and numeric values into formats Python can work with.
    cleaned_df["date"] = pd.to_datetime(
        cleaned_df["date"], errors="coerce"
    )

    cleaned_df["quantity"] = pd.to_numeric(
        cleaned_df["quantity"], errors="coerce"
    )

    cleaned_df["unit_price"] = pd.to_numeric(
        cleaned_df["unit_price"], errors="coerce"
    )

    # Remove unnecessary spaces from product names.
    cleaned_df["product"] = cleaned_df["product"].astype("string").str.strip()

    # Remove records with missing or invalid essential information.
    cleaned_df = cleaned_df.dropna(subset=required_columns)

    # Sales quantities and prices must be positive to be useful.
    cleaned_df = cleaned_df[
        (cleaned_df["quantity"] > 0) &
        (cleaned_df["unit_price"] > 0) &
        (cleaned_df["product"] != "")
    ]

    # Remove repeated records to avoid counting the same sale twice.
    cleaned_df = cleaned_df.drop_duplicates()

    if cleaned_df.empty:
        raise ValueError("No valid sales records remain after cleaning.")

    # Confirm that the cleaned data meets all validation requirements.
    validate_sales_data(cleaned_df)

    return cleaned_df.reset_index(drop=True)
