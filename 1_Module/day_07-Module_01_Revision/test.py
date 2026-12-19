# numbers = [1, 2, 3, 4, 5]

# result = [num * 2 for num in numbers if num % 2 == 0]

# print(result)

numbers1 = [1, 2, 3, 4, 5]
numbers = []
def calculate_average(numbers):
    if len(numbers) == 0:
        return "No elements found"
    return sum(numbers) / len(numbers)

print(calculate_average(numbers1))
print(calculate_average(numbers))