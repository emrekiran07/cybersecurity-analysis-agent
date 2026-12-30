import pandas as pd

from src.config import SEVERITY_MAPPING
from src.utils.validation import validate_dataframe

def analyze_missing_values(df: pd.DataFrame) -> dict:
    """Analyze missing values for each column in the dataset."""

    validate_dataframe(df)

    missing_count = df.isna().sum()

    missing_percentage = (missing_count / len(df) * 100).round(2)

    missing_report = {}

    for column in df.columns:
        missing_report[column] = {
            "missing_count": int(missing_count[column]),
            "missing_percentage": float(missing_percentage[column])
        }

    return missing_report

def analyze_duplicates(df: pd.DataFrame) -> dict:
    """Analyze duplicate reports and repeated descriptions."""

    validate_dataframe(df, {"CVE-ID", "DESCRIPTION"})

    description_counts = df["DESCRIPTION"].value_counts(sort=False)

    repeated_counts = description_counts[description_counts > 1]

    duplicate_report = {}

    duplicate_report["exact_duplicate_rows"] = int(df.duplicated().sum())
    duplicate_report["duplicate_cve_ids"] = int(df["CVE-ID"].duplicated().sum())
    duplicate_report["duplicate_descriptions"] = int(description_counts.sum() - len(description_counts))
    duplicate_report["records_with_repeated_descriptions"] = int(repeated_counts.sum())
    duplicate_report["unique_repeated_descriptions"] = int(len(repeated_counts))
    duplicate_report["unique_descriptions"] = int(len(description_counts))

    return duplicate_report

def analyze_label_conflicts(df: pd.DataFrame) -> dict:
    """Analyze label conflicts before and after binary mapping."""

    validate_dataframe(df, {"DESCRIPTION", "SEVERITY"})

    analysis_df = df[["DESCRIPTION", "SEVERITY"]].copy()

    analysis_df = analysis_df.dropna(subset=["DESCRIPTION", "SEVERITY"])

    analysis_df["BINARY_LABEL"] = analysis_df["SEVERITY"].map(SEVERITY_MAPPING)

    if analysis_df["BINARY_LABEL"].isna().any():
        raise ValueError("Unknown severity labels detected.")

    multiclass_conflicts = int((analysis_df.groupby("DESCRIPTION")["SEVERITY"].nunique() > 1).sum())

    binary_conflicts = int((analysis_df.groupby("DESCRIPTION")["BINARY_LABEL"].nunique() > 1).sum())

    resolved_conflicts = multiclass_conflicts - binary_conflicts

    if multiclass_conflicts > 0:
        conflict_reduction_percentage = round(resolved_conflicts / multiclass_conflicts * 100, 2)
    else:
        conflict_reduction_percentage = None

    conflict_report = {
        "multiclass_conflicts": multiclass_conflicts,
        "binary_conflicts": binary_conflicts,
        "resolved_conflicts": resolved_conflicts,
        "conflict_reduction_percentage": conflict_reduction_percentage
    }

    return conflict_report

def analyze_data_quality(df: pd.DataFrame) -> dict:
    """Generate a comprehensive data quality report."""

    quality_report = {
        "missing_values": analyze_missing_values(df),
        "duplicates": analyze_duplicates(df),
        "label_conflicts": analyze_label_conflicts(df)
    }

    return quality_report

if __name__ == "__main__":
    import json

    from src.tools.data_loader import load_dataset

    df = load_dataset()

    quality_report = analyze_data_quality(df)

    print(json.dumps(quality_report, indent=4, allow_nan=False))