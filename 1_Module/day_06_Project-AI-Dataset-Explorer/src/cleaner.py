import pandas as pd


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    # 1. Make a copy of the original DataFrame.
    copy_df = df.copy()

    # 2. Remove duplicate records.
    copy_df = copy_df.drop_duplicates()

    # 3. Fill missing age values with the median.
    copy_df["age"] = copy_df["age"].fillna(copy_df["age"].median())


    # 4. Fill missing salary values with the median.
    copy_df["salary"] = copy_df["salary"].fillna(copy_df["salary"].median())

    # 5. Fill missing city values with "Unknown".
    copy_df["city"] = copy_df["city"].fillna("Unknown")

    # 6. Fill missing department values with "Unknown".
    copy_df["department"] = copy_df["department"].fillna("Unknown")

    # 7. Return the cleaned DataFrame.
    return copy_df