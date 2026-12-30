import pandas as pd
import pytest

from src.utils.validation import validate_dataframe

def test_empty_dataframe():
    df = pd.DataFrame()

    with pytest.raises(ValueError, match="Dataset is empty."):
        validate_dataframe(df)

def test_missing_required_columns():
    df = pd.DataFrame({
        "ID": [1, 2, 3],
        "DESCRIPTION": ["A", "B", "C"]
    })

    required_columns = {"DESCRIPTION", "SEVERITY"}

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_dataframe(df, required_columns)

def test_valid_dataframe():
    df = pd. DataFrame({
        "DESCRIPTION": ["A", "B", "C"],
        "SEVERITY": ["LOW", "HIGH", "MEDIUM"]
    })

    required_columns = {"DESCRIPTION", "SEVERITY"}

    assert validate_dataframe(df, required_columns) is None