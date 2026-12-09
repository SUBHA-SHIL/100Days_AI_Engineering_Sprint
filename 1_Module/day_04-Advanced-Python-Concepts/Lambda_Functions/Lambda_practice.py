# Regular Python function
def square(num):
    return num * num
print(square(5))

# Using lambda function
square = lambda number: number / number
print(square(6))

add = lambda a, b: a + b
print(add(4,5))

# With multiple arguements
calculate_total = lambda price, quantity: price * quantity
print(calculate_total(100, 56))

# With conditional expressions
check_age = lambda age: "Adult" if age >= 18 else "Minor"
print(check_age(12))

# Using map
    # In loop
numbers = [1, 2, 4, 5, 6]
squared = []
for number in numbers:
    squared.append(number ** 2)
print(squared)

    # Using lambda
numbers = [9, 8, 7, 6, 5, 4]
cubed = list(map(lambda number: number ** 3, numbers)) # Here list comprehension also could be used.
print(cubed)

# Lambda with filter()
numbers = [2, 4, 5, 6, 8, 5,19]
search = list(filter(lambda num: num > 6, numbers))
print(search)

# Lambda with sorted()
employees = [
    {"name": "Rahul", "salary": 30000},
    {"name": "Amit", "salary": 45000},
    {"name": "Ravi", "salary": 25000},
    {"name": "Sam", "salary": 40000}
]

sorted_emp = sorted(employees, key=lambda employee: employee["salary"])
print(sorted_emp)