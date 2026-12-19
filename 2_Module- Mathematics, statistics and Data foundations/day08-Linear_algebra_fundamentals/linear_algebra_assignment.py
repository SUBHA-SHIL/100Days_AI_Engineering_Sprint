import numpy as np

learning_rate = 0.01
epochs = 100
accuracy = 95.5

scores = np.array([85, 90, 78, 92, 88])
print(scores)
print(scores.ndim)
print(scores.shape)
print(scores.size)
print(scores[0], scores[4])

students = np.array([
    [85, 90, 78],
    [70, 80, 88],
    [92, 95, 89],
    [65, 75, 80]
])

print(students)
print(students.ndim)
print(students.shape)
print(students.size)
print(students.shape)

print(students[0])
print(students[1, 1])
print(students[2, 2])
print(students[0:2,])
print(students[:,0])

row_vector = np.array([[10, 20, 30]])
column_vector = np.array([[10], [20], [30]])
print(row_vector.shape)
print(column_vector.shape)
# they differ because their shapes are different one shows row wise and another column wise

