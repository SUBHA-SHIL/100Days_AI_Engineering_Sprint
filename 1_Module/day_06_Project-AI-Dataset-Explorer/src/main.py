from loader import load_dataset

file_path = r"C:\Users\DELL\Desktop\100daysAIEngineer\1_Module\day_06_Project-AI-Dataset-Explorer\data\sample_employees.csv"

df = load_dataset(file_path)

print(df.head())
print(df.shape)