from typing import TypedDict


class Employees(TypedDict):
    id: int
    name: str
    age: int
    salary: float


employees: list[Employees] = [
    {"id": 1, "name": "Rahul", "age": 24, "salary": 30000.0},
    {"id": 2, "name": "Amit", "age": 28, "salary": 45000.0},
    {"id": 3, "name": "Ravi", "age": 22, "salary": 25000.0},
    {"id": 4, "name": "Sam", "age": 30, "salary": 40000.0},
    {"id": 5, "name": "John", "age": 26, "salary": 35000.0}
]

def create_total_salary(employees: list[Employees]) -> float:
    return sum(employee["salary"] for employee in employees)
print(create_total_salary(employees))

def calculate_average_salary(employees: list[Employees]) -> float:
    if not employees:
        print("No data found")
        return 0.0
    return sum(employee["salary"] for employee in employees) / len(employees)
print(calculate_average_salary(employees))

def get_employee_names(employees: list[Employees]) -> list[str]:
    return [emp["name"] for emp in employees]
print(get_employee_names(employees))

def filter_by_age(employees: list[Employees], age: int) -> list[Employees]:
    return [emp for emp in employees
            if emp['age'] >= age
    ]
print(filter_by_age(employees, 24))

def find_employee(employees: list[Employees], emp_id: int) -> Employees | None:
    for employee in employees:
        if employee["id"] == emp_id:
            return employee

    return None
print(find_employee(employees, 1))

def display_employee(employee: Employees) -> None:
        print(
        f"ID: {employee['id']}, "
        f"Name: {employee['name']}, "
        f"Age: {employee['age']}, "
        f"Salary: {employee['salary']}"
    )
print(display_employee(employees[1]))

def returns_formatted_string(salary: int | float) -> str:
    formatted = f"Salary: ${salary:,.2f}"
    return formatted
print(returns_formatted_string(45000))


print(find_employee(employees, 100))
print(returns_formatted_string(45000.50))