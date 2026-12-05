# import numpy as np


# # Numpy Array
# nums = np.array([10, 20, 30, 40, 50])
# print(nums)
# print(type(nums))

# # Arrays with built-in functions
# zeros = np.zeros(5)
# print("Array of zeros: ", zeros)

# ones = np.ones(5)
# print("Array of ones: ", ones)

# full = np.full(5, 7)
# print("Array with a fixed value: ", full)

# numbers = np.arange(1, 9)
# print("Array with sequential numbers: ", numbers)

# values = np.linspace(0, 10, 5)
# print("Array with equally spaced values: ", values)

# one_dim = np.array([10, 20, 40])

# two_dim = np.array([
#     [1, 2, 3],
#     [4, 5, 6]
# ])

# three_dim = np.array([
#     [[1, 2], [3, 4]],
#     [[5, 6], [7, 8]]
# ])

# print("One dimensional: ", one_dim)
# print("Two dimensional: ", two_dim)
# print("Three dimensional: ", three_dim)

import numpy as np

scores = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 100],
    [60, 65, 70]
])

print("The complete Array: ", scores)
print("Dimension of the array: ", scores.ndim)
print("Shape: ", scores.shape)
print("Size: ", scores.size)

print("Average: ", np.mean(scores))
print("Average marks of each subject: ", np.mean(scores, axis=0))
print("Average marks of each student: ", np.mean(scores, axis=1))

print("Minimum score: ", np.min(scores))
print("Maximum Score: ", np.max(scores))

print("Increasing 5 marks: \n", scores + 5)

matrix = scores.reshape(2, 3, 2)
print("Reshaped into 3-D matrix: \n", matrix)


