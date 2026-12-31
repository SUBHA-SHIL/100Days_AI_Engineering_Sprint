from loader import load_dataset

DATA_PATH = r"C:\Users\DELL\Desktop\100daysAIEngineer\2_Module- Mathematics, statistics and Data foundations\day_14-Project-Statistical-Data-Analysis-System\data\student_performance.csv"

def main():
    df = load_dataset(DATA_PATH)

    print("Dataset loaded successfully!")
    print("First five records")
    print(df.head())

    print("Dataset Shape: ")
    print(df.shape)



if __name__ == "__main__":
    main()