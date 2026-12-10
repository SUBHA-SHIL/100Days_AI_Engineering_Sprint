# Common python iterables

numbers = [10, 20, 30] # List
names = ("Subha", "Amit", "Deep") # Tuple
message = 'Hello' # String
unique_number = {1, 2, 3} # Set
employee = {'name': "Someone", "age": 34} # Dictionary

for msg in message:
    print(msg)

iterator = iter(numbers)
print(iterator)
print(next(iterator))
print(next(iterator))
print(next(iterator))

iterator = iter(names)
while True:
    try:
        value = next(iterator)
        print(value)
    except StopIteration:
        break