import pandas as pd

from langchain.tools import tool

from src.tools.data_profiling import profile_dataset

from src.tools.data_quality import (
    analyze_missing_values,
    analyze_duplicates,
    analyze_label_conflicts
)

def build_tools(df: pd.DataFrame) -> list:
    """Create LangChain tools that share the same DataFrame."""

    @tool
    def get_dataset_profile() -> dict:
        """Get the dataset's row count, column count, column names,
        data types and memory usage.
        """

        return profile_dataset(df)

    @tool
    def get_missing_values() -> dict:
        """Analyze missing values in the dataset and return the
        missing count and percentage for each column.
        """

        return analyze_missing_values(df)

    @tool
    def get_duplicates() -> dict:
        """Identify duplicate rows, duplicate CVE identifiers,
        repeated descriptions and unique description counts.
        """

        return analyze_duplicates(df)

    @tool
    def get_label_conflicts() -> dict:
        """Identify identical vulnerability descriptions with
        conflicting severity labels before and after binary mapping.
        """

        return analyze_label_conflicts(df) 

    return [
        get_dataset_profile,
        get_missing_values,
        get_duplicates,
        get_label_conflicts
    ]

