
from pathlib import Path

from src.inspector import inspect_dataset
from src.loader import load_dataset
from src.cleaner import clean_dataset
from src.analyzer import analyze_dataset
from src.visualizer import visualize_dataset
from src.exporter import export_dataset


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_PATH = PROJECT_ROOT / "data" / "sample_employees.csv"
OUTPUT_PATH = PROJECT_ROOT / "output" / "cleaned_emp.csv"


def main():

    print("\n========== AI DATASET EXPLORER ==========")

    # 1. Load Dataset
    df = load_dataset(str(DATASET_PATH))

    # 2. Inspect Dataset
    inspect_dataset(df)

    # 3. Clean Dataset
    cleaned_df = clean_dataset(df)

    print("\nMissing Values After Cleaning:")
    print(cleaned_df.isnull().sum())

    print("\nDuplicates After Cleaning:")
    print(cleaned_df.duplicated().sum())

    # 4. Analyze Dataset
    analyze_dataset(cleaned_df)

    # 5. Visualize Dataset
    visualize_dataset(cleaned_df)

    # 6. Export Dataset
    export_dataset(cleaned_df, str(OUTPUT_PATH))

    print("\nDataset processing completed successfully!")


if __name__ == "__main__":
    main()
