import pandas as pd

def export_dataset(df: pd.DataFrame, output_path: str) -> None:
    try:
        df.to_csv(output_path, index=False)
        print(f"Dataset Successfully exported to: {output_path}")
    except OSError as error:
        print(f"Error exporting dataset: {error}")