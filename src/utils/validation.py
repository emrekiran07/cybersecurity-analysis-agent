import pandas as pd

def validate_dataframe(df: pd.DataFrame, required_columns: set[str] | None = None) -> None:
    """Validate a Dataframe and its required columns."""

    if df.empty:
        raise ValueError("Dataset is empty.")

    if required_columns is not None:
        missing_columns = required_columns - set(df.columns)

        if missing_columns:
            raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    