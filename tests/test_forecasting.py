
import pandas as pd
import pytest

from src.forecasting.forecasting import forecast_sales


# Provides historical sales from three different months for testing.
def sample_sales_data():
    return pd.DataFrame({
        "date": pd.to_datetime([
            "2026-01-05",
            "2026-02-05",
            "2026-03-05"
        ]),
        "product": ["Coffee", "Tea", "Cake"],
        "quantity": [10, 20, 15],
        "unit_price": [25.00, 18.00, 35.00]
    })


# Checks that the model generates the requested number of forecasts.
def test_forecast_sales():
    result = forecast_sales(sample_sales_data(), periods=3)

    assert len(result) == 3
    assert list(result.columns) == ["month", "predicted_revenue"]


# Checks that forecasted revenue is never negative.
def test_forecast_revenue_is_not_negative():
    result = forecast_sales(sample_sales_data(), periods=2)

    assert (result["predicted_revenue"] >= 0).all()


# Checks that the model rejects datasets with insufficient history.
def test_insufficient_sales_history():
    data = sample_sales_data().iloc[:1]

    with pytest.raises(ValueError, match="At least two months"):
        forecast_sales(data)


# Checks that invalid forecast periods are rejected.
def test_invalid_forecast_periods():
    with pytest.raises(ValueError, match="positive whole number"):
        forecast_sales(sample_sales_data(), periods=0)
