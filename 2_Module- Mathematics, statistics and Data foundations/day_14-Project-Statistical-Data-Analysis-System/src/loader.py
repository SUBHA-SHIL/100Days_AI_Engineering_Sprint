import pandas as pd


def load_dataset(file_path: str) -> pd.DataFrame:
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError as er:
        raise FileNotFoundError(
            f"Dataset not found at path: {file_path}"
        ) from er
