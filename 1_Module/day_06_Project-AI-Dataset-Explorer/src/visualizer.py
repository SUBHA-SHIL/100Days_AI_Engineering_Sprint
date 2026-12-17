import pandas as pd
import matplotlib.pyplot as plt

def visualize_dataset(df: pd.DataFrame) -> None:
    
    print("\nSalary Distribution")
    plt.figure(figsize=(8, 5))
    plt.hist(df["salary"], bins=10, edgecolor="black")
    plt.title("Salary Distribution")
    plt.xlabel("Salary")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()

    emp_count = df.groupby("department").size()

    plt.figure(figsize=(8, 5))
    plt.bar(emp_count.index, emp_count.values)
    plt.title("Employee count by department")
    plt.xlabel("Department")
    plt.ylabel("Employee count")
    plt.tight_layout()
    plt.show()

    avg_salary = df.groupby("department")["salary"].mean()

    plt.figure(figsize=(8, 5))
    plt.bar(avg_salary.index, avg_salary.values)
    plt.title("Average salary by department")
    plt.xlabel("Department")
    plt.ylabel("Average Salary")
    plt.tight_layout()
    plt.show()
