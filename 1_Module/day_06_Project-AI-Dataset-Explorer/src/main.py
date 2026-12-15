from inspector import inspect_dataset
from loader import load_dataset
from cleaner import clean_dataset
from analyzer import analyze_dataset



file_path = r"C:\Users\DELL\Desktop\100daysAIEngineer\1_Module\day_06_Project-AI-Dataset-Explorer\data\sample_employees.csv"

df = load_dataset(file_path)

# print(df.head())
# print(df.shape)

# inspect_dataset(df)
# cleaned_df = clean_dataset(df)
# print(cleaned_df.isnull().sum())
# print("Duplicates: ", cleaned_df.duplicated().sum())

analyze_dataset(df)
