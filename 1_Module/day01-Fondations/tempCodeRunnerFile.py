import numpy as np

scores = np.array([
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 100],
    [60, 65, 70]
])

print("The complete Array: ", scores)
print(scores.ndim)
print(scores.shape)
print(scores.size)

print(np.mean(scores))
print(np.mean(scores, axis=0))
print(np.mean(scores, axis=1))

print(np.min(scores))
print(np.max(scores))

print(scores + 5)

matrix = scores.reshape(2, 3, 2)
print(matrix)


