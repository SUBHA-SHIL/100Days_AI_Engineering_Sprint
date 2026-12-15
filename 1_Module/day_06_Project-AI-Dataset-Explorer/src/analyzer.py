
import pandas as pd


def analyze_dataset(df: pd.DataFrame) -> None:

    # A. Salary Statistics
    print("\n========== SALARY STATISTICS ==========")

    print("Average Salary:", df["salary"].mean())
    print("Median Salary:", df["salary"].median())
    print("Salary Standard Deviation:", df["salary"].std())
    print("Minimum Salary:", df["salary"].min())
    print("Maximum Salary:", df["salary"].max())

    # B. Age Statistics
    print("\n========== AGE STATISTICS ==========")

    print("Average Age:", df["age"].mean())
    print("Median Age:", df["age"].median())

    # C. Department Analysis
    print("\n========== DEPARTMENT ANALYSIS ==========")

    department_count = df.groupby("department").size()
    print("\nEmployee Count per Department:")
    print(department_count)

    department_salary = df.groupby("department")["salary"].mean()
    print("\nAverage Salary per Department:")
    print(department_salary)

    # D. Overall Summary
    print("\n========== OVERALL SUMMARY ==========")

    print("Total Employees:", len(df))
    print("Number of Departments:", df["department"].nunique())

    highest_paid_employee = df.loc[df["salary"].idxmax()]

    print("\nHighest-Paid Employee:")
    print("Name:", highest_paid_employee["name"])
    print("Salary:", highest_paid_employee["salary"])

    print("\n======================================")
