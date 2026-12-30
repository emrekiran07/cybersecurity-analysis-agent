import pandas as pd

from src.utils.validation import validate_dataframe

def profile_dataset(df: pd.DataFrame) -> dict:
    """Generate a structured overview of the dataset"""

    validate_dataframe(df)

    row_count = df.shape[0]
    column_count = df.shape[1]
    columns = df.columns.to_list()
    data_types = df.dtypes.astype(str).to_dict()

    memory_usage_mib = round(float(df.memory_usage(deep=True).sum() / 1024**2), 2)

    dataset_profile = {
        "row_count": row_count,
        "column_count": column_count,
        "columns": columns,
        "data_types": data_types,
        "memory_usage_mib": memory_usage_mib
    }

    return dataset_profile

if __name__ == "__main__":
    import json
    from src.tools.data_loader import load_dataset

    df = load_dataset()

    profile = profile_dataset(df)

    print(json.dumps(profile, indent=4, allow_nan=False))