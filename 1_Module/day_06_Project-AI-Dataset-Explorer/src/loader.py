import pandas as pd


def load_dataset(file_path: str) -> pd.DataFrame:
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError as error:
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        ) from error