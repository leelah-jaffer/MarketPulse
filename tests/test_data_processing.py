
import pandas as pd
import pytest

from src.data_processing.validation import validate_sales_data


# Creates a small valid dataset that can be reused by the tests.
@pytest.fixture
def valid_sales_data():
    return pd.DataFrame({
        "date": pd.to_datetime(["2026-01-01", "2026-01-02"]),
        "product": ["Coffee", "Tea"],
        "quantity": [2, 3],
        "unit_price": [25.00, 18.00]
    })


# Checks that valid sales information passes without errors.
def test_valid_sales_data(valid_sales_data):
    validate_sales_data(valid_sales_data)


# Checks that an empty dataset is rejected.
def test_empty_dataset():
    with pytest.raises(ValueError, match="empty"):
        validate_sales_data(pd.DataFrame())


# Checks that required columns cannot be missing.
def test_missing_columns():
    df = pd.DataFrame({"product": ["Coffee"]})

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_sales_data(df)


# Checks that missing information is detected.
def test_missing_values(valid_sales_data):
    valid_sales_data.loc[0, "product"] = None

    with pytest.raises(ValueError, match="missing values"):
        validate_sales_data(valid_sales_data)


# Checks that negative quantities are rejected.
def test_invalid_quantity(valid_sales_data):
    valid_sales_data.loc[0, "quantity"] = -1

    with pytest.raises(ValueError, match="greater than zero"):
        validate_sales_data(valid_sales_data)


# Checks that zero prices are rejected.
def test_invalid_price(valid_sales_data):
    valid_sales_data.loc[0, "unit_price"] = 0

    with pytest.raises(ValueError, match="greater than zero"):
        validate_sales_data(valid_sales_data)


# Checks that incorrectly formatted dates are rejected.
def test_invalid_date():
    df = pd.DataFrame({
        "date": ["not-a-date"],
        "product": ["Coffee"],
        "quantity": [2],
        "unit_price": [25.00]
    })

    with pytest.raises(ValueError, match="datetime"):
        validate_sales_data(df)
