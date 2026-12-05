# name = "Subha"
# age = 21
# programming_language = "Python"
# isLearningAI = True

# print(name)
# print(age)
# print(programming_language)
# print(isLearningAI)

# print(type(name))
# print(type(age))
# print(type(programming_language))
# print(type(isLearningAI))

# string = "2026"
# integer = 500

# print(type(int(string)));
# print(type(str(integer)));


for number in range(1, 6):

    if number == 3:
        continue

    if number == 5:
        break

    print(number)


coordinates = (10, 20)

print(coordinates[0])
print(coordinates[1])

numbers = {1, 2, 3, 4}

print(numbers)  # {1, 2, 3, 4}

numbers.add(5)
numbers.remove(2)

print(numbers)

# List comprehension

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_squares = [
    number ** 2 for number in numbers
    if number % 2 == 0
]
print(even_squares)

# Transforming Dictionaries
users = [
    {"name": "A", "age": 39},
    {"name": "B", "age": 9},
    {"name": "C", "age": 29},
    {"name": "D", "age": 19}
]

adult_names = [
    user["name"] for user in users
    if user["age"] >= 18
]

print(adult_names)

# Exception handling --> try, except, else and finally
# try:
#     number = int(input("Enter a number: "))
#     result = 100 / number

# except ValueError:
#     print("Please enter a valid number.")

# except ZeroDivisionError:
#     print("Cannot divided by zero.")

# else:
#     print("Result", result)

# finally:
#     print("Execution Ends")

# Raising customised exception

def withdraw(balance: float, amount: float) -> float:
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise ValueError("Insufficuent Balance")

    return balance - amount;

print(withdraw(4000, 3000))

