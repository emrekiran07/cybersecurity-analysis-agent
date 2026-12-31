from langchain.tools import tool

from src.tools.data_loader import load_dataset
from src.tools.data_profiling import profile_dataset

from src.tools.data_quality import (
    analyze_missing_values,
    analyze_duplicates,
    analyze_label_conflicts
)

@tool
def get_dataset_profile() -> dict:
    """Get the dataset's row count, column count, column names,
    data types and memory usage.
    """

    df = load_dataset()

    return profile_dataset(df)

@tool
def get_missing_values() -> dict:
    """Analyze missing values in the dataset and return the
    missing count and percentage for each column.
    """

    df = load_dataset()

    return analyze_missing_values(df)

@tool
def get_duplicates() -> dict:
    """Identify duplicate rows, duplicate CVE identifiers,
    repeated descriptions and unique description counts.
    """

    df = load_dataset()

    return analyze_duplicates(df)

@tool
def get_label_conflicts() -> dict:
    """Identify identical vulnerability descriptions with
    conflicting severity labels before and after binary mapping.
    """

    df = load_dataset()

    return analyze_label_conflicts(df)

if __name__ == "__main__":

    print("Tool Name:")
    print(get_dataset_profile.name)

    print("\nTool Description:")
    print(get_dataset_profile.description)

    print("\nTool Arguments:")
    print(get_dataset_profile.args)