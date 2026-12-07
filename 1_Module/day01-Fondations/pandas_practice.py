import pandas as pd

df = pd.read_csv(r"1_Module\day01-Fondations\epm.csv")

print("Complete Data: \n", df)

print("First 3 records: ", df.head(3))
print("Shape of you: ", df.shape)
print("Information: \n")
df.info()
print("High Salaries: \n", df[df["salary"] > 30000])
print("Mumbai Employees: \n", df[df["city"] == "Mumbai"])
print("Required Employees: \n", df[
    (df["age"] > 23) & 
    (df["salary"] >= 30000)])
print("Average salary: \n", df['salary'].mean())
print("Maximum salary: \n", df["salary"].max())

result = df[df["salary"] > 30000]
result.to_csv("high_salary.csv", index=False)




# data = {
#     "name": ["Rahul", "Amit", "Ravi", "Sam", "John"],
#     "age": [22, 25, 30, 28, 24],
#     "city": ["Delhi", "Mumbai", "Kolkata", "Delhi", "Mumbai"],
#     "salary": [25000, 35000, 45000, 30000, 28000]
# }

# df = pd.DataFrame(data)

# # Print complete DataFrame
# print("The complete DataFrame: \n", df)

# # Print it's shape
# print(df.shape)

# # Print all column names
# print(df.columns)

# # Print all data types
# print(df.dtypes)

# # Display first 3 rows
# print(df.head(3))

# # Display last 2 rows
# print(df.tail(2))

# # Display statistical summary
# print(df.describe())

# # Select only the name column
# print("\nName: \n", df["name"])

# # Select name and salary
# print("\n Name and Salary: \n", df[["name", "salary"]])

# # Average salary
# print("\nAverage salary: ", df["salary"].mean())