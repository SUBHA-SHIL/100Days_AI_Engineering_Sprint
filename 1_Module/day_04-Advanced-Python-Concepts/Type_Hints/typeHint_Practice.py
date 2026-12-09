from typing import TypedDict


# Function using type hints
def calc_total(price: float, quantity: int) -> float:
    return price * quantity
print(calc_total(40.3, 15))

# With multiple parameters
def create_user(name: str, age: int, is_active: bool) -> dict:
    return {
        "name": name,
        "age": age,
        "is_active": is_active,
        "role": "admin"
    }
user = create_user("Rahul", 23, True)
print(user)

# TYPE HINT WITH COLLECTIONS
# A. Lists
salaries = [34000, 20000, 45500]
def calculate_avg(salaries: list[float]) -> float:
    return sum(salaries)/len(salaries)
print(calculate_avg(salaries))

# B. Tuples
users: tuple[str, int, bool] = ("Rohit", 45, True)
print(users)

# C. Dictionaties
employees: dict[str, str | int] = {
    "name": "Subha",
    "age": 43,
    "is_active": False
}
print(employees)

# D. Sets
unique_ids: set[int] = {101,102, 103, 104}

# Type hints with structured dictonaries

class Employee(TypedDict):
    id: int
    name: str
    age: int
    salary: float

employees: list[Employee] = [
    {
        "id": 101,
        "name": "Subha",
        "age": 23,
        "salary": 1232.32
    },
    {
        "id":102,
        "name": "Deep",
        "age": 13,
        "salary": 23000.34
    }
]
def get_employee_names(employees: list[Employee]) -> list[str]:
    return [employee["name"] for employee in employees]
print(get_employee_names(employees))