import pandas as pd

data = {
    "name": ["Rahul", "Amit", "Ravi", "Sam", "John", "Amit"],
    "age": [22, None, 30, 28, None, None],
    "city": ["Delhi", "Mumbai", None, "Delhi", "Mumbai", "Mumbai"],
    "salary": [25000, 35000, 45000, None, 28000, 35000]
}

df = pd.DataFrame(data)
print(df)

print("Count Missing values of each column: \n", df.isnull().sum().sum())

df["age"] = df["age"].fillna(df["age"].median())
print("Filling age: \n", df)

df["salary"] = df["salary"].fillna(df["salary"].mean())
print("Filling salary: \n", df)

df["city"] = df["city"].fillna("Unknown")
print("Fiiling cities: \n", df)

df = df.drop_duplicates()
print("Removed duplicates: \n", df)

sorted = df.sort_values(by="salary", ascending=False)
print("Sorted salary in descending: \n", sorted)

avg_sal = df.groupby("city")["salary"].mean()
print(avg_sal)

stats_byCity = df.groupby("city")["salary"].agg(["sum", "mean", 'min', "max"])
print("Stats info: \n", stats_byCity)

df.to_csv("cleaned_employees.csv", index=False)