employees = [
    {"id": 1, "name": "Rahul", "age": 24, "salary": 30000},
    {"id": 2, "name": "Amit", "age": 28, "salary": 45000},
    {"id": 3, "name": "Ravi", "age": 22, "salary": 25000},
    {"id": 4, "name": "Sam", "age": 30, "salary": 40000},
    {"id": 5, "name": "John", "age": 26, "salary": 35000}
]

squared = lambda number: number * number
print(squared(4))

result = lambda a, b, c: a + b + c
print(result(1, 2, 3))

all_emp_names = list(map(lambda name: name["name"], employees))
print(all_emp_names)

increased_salary = list(map(lambda emp: {**emp, 'salary': round(emp["salary"] * 1.10, 2)}, employees))
print(increased_salary)

more_salary = list(filter(lambda emp:emp["salary"] > 30000, employees))
print("\nSalary more than 30000: \n", more_salary)

more_age = list(filter(lambda age: age["age"] >= 25, employees))
print('\nMore aged: \n', more_age)

sorted_salary = sorted(employees, key=lambda employee: employee["salary"])
print("\nSorted by salary: \n", sorted_salary)

sorted_age = sorted(employees, key=lambda employee: employee["age"], reverse=True)
print("\nSorted by age in desc: \n", sorted_age)

total_sal = sum(map(lambda emp: emp["salary"], employees))
print(total_sal)