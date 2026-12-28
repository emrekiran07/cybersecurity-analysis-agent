from pathlib import Path
import shutil

import pandas as pd
import kagglehub

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data" / "raw"

DATASET_NAME = "stanislavvinokur/cve-and-cwe-dataset-1999-2025/versions/1"

FILE_NAME = "CVE_CWE_2025.csv"

DATASET_PATH = DATA_DIR / FILE_NAME

def download_dataset() -> None:
    """Download the dataset from Kaggle and save it locally."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    dataset_path = kagglehub.dataset_download(DATASET_NAME)
    dataset_path = Path(dataset_path)

    source = dataset_path / FILE_NAME

    if not source.is_file():
        raise FileNotFoundError(f"Expected CSV file not found at {source}")
    
    shutil.copy2(source, DATASET_PATH)

def load_dataset() -> pd.DataFrame:
    """Load the cybersecurity dataset from the local directory."""

    if not DATASET_PATH.is_file():
        download_dataset()

    return pd.read_csv(DATASET_PATH)

if __name__=="__main__":
    df = load_dataset()

    print("Dataset loaded successfully.")
    print("Dataset shape:", df.shape)
    print(df.head())
