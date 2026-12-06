import pandas as pd

data = {
    "name": ["Rahul", "Amit", "Ravi", "Sam", "John"],
    "age": [22, 25, 30, 28, 24],
    "city": ["Delhi", "Mumbai", "Kolkata", "Delhi", "Mumbai"],
    "salary": [25000, 35000, 45000, 30000, 28000]
}

df = pd.DataFrame(data)

# Print complete DataFrame
print("The complete DataFrame: \n", df)

# Print it's shape
print(df.shape)

# Print all column names
print(df.columns)

# Print all data types
print(df.dtypes)

# Display first 3 rows
print(df.head(3))

# Display last 2 rows
print(df.tail(2))

# Display statistical summary
print(df.describe())

# Select only the name column
print("\nName: \n", df["name"])

# Select name and salary
print("\n Name and Salary: \n", df[["name", "salary"]])

# Average salary
print("\nAverage salary: ", df["salary"].mean())