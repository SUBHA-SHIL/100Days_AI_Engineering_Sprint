import pandas as pd


def inspect_dataset(df: pd.DataFrame) -> None:
    print("\n========== DATASET INSPECTION ==========")

    print("\n1. Dataset Shape:")
    print(df.shape)

    print("\n2. Column Names:")
    print(df.columns.tolist())

    print("\n3. Data Types:")
    print(df.dtypes)

    print("\n4. First Five Rows:")
    print(df.head())

    print("\n5. Missing Values:")
    print(df.isnull().sum())

    print("\n6. Duplicate Count:")
    print(df.duplicated().sum())

    print("\n7. Statistical Summary:")
    print(df.describe())

    print("\n========================================")