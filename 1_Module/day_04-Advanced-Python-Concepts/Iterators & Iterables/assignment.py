employees = [
    "Rahul",
    "Amit",
    "Ravi",
    "Sam",
    "John"
]

iterator = iter(employees)
print(next(iterator))
print(next(iterator))
print(next(iterator))

while True:
    try:
        value = next(iterator)
        print(value)
    except StopIteration:
        break


company = "OpenAI"
iterator = iter(company)
print(next(iterator))
print(next(iterator))
print(next(iterator))

employee = {
    "name": "Rahul",
    "age": 25,
    "salary": 35000
}
iterator = iter(employee)
print(next(iterator))
print(next(iterator))
print(next(iterator))
