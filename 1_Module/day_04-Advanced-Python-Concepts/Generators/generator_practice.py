employees = [
    {"id": 1, "name": "Rahul", "age": 24, "salary": 30000},
    {"id": 2, "name": "Amit", "age": 28, "salary": 45000},
    {"id": 3, "name": "Ravi", "age": 22, "salary": 25000},
    {"id": 4, "name": "Sam", "age": 30, "salary": 40000},
    {"id": 5, "name": "John", "age": 26, "salary": 35000}
]

def generate_numbers():
    for nums in range(1, 11):
        yield nums

number = generate_numbers()
for num in number:
    print(num)

def generate_squares():
    for nums in range(1,11):
        yield nums * nums

squares = generate_squares()
for num in squares:
    print(num)

def generate_employee_names(employees):
    for employee in employees:
        yield employee["name"]

emp_names = generate_employee_names(employees)
for name in emp_names:
    print(name)

def generate_high_salary_employees(employees, mininum_salary: int):
    for employee in employees:
        if employee["salary"] >= mininum_salary:
            yield employee

min_salaries = generate_high_salary_employees(employees, 32000)
for salary in min_salaries:
    print(salary)


squared = (number ** 2 for number in range(1, 21))
for i in range(1, 6):
    print(next(squared))

def generator():
    yield 1
    yield 2
    yield 3
generate = generator()
while True:
    try:
        value = next(generate)
        print(value)
    except StopIteration:
        break