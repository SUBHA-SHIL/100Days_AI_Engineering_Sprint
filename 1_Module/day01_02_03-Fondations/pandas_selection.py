import pandas as pd

data = {
    "name": ["Rahul", "Amit", "Ravi", "Sam", "John"],
    "age": [22, 25, 30, 28, 24],
    "city": ["Delhi", "Mumbai", "Kolkata", "Delhi", "Mumbai"],
    "salary": [25000, 35000, 45000, 30000, 28000]
}

df = pd.DataFrame(data)

print(df.loc[0])
print(df.iloc[0])
print(df.loc[:, ["name", "salary"]])
print(df.iloc[0:3])
print(df[df["salary"] > 30000])

df["bonus"] = df["salary"] * 0.1
df["tax"] = df["salary"].apply(
    lambda salary: salary * 0.05
)


df["total_compensation"] = df["salary"] + df["bonus"]
print(df)