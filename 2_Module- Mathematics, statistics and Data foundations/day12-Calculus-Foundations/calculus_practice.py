import numpy as np


def f(x):
    return x ** 2

x = 3
h = 0.000001

derivative = (f(x + h) - f(x)) / h

print("Numerical derivative:", derivative)


x = np.array([1, 2, 3, 4, 5])

y = x ** 2

derivative = np.gradient(y)

print("Values:", y)
print("Approximate derivatives:", derivative)