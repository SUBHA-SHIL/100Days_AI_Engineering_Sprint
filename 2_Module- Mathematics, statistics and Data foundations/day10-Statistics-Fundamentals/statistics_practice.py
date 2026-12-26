import numpy as np

data = np.array([10, 20, 20, 30, 40, 50, 60, 100])

print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Mode:", 20)  # Most frequent value in this dataset

print("Minimum:", np.min(data))
print("Maximum:", np.max(data))
print("Range:", np.ptp(data))

print("Variance:", np.var(data))
print("Standard deviation:", np.std(data))

print("Q1:", np.percentile(data, 25))
print("Q2:", np.percentile(data, 50))
print("Q3:", np.percentile(data, 75))

from statistics import mode

marks = np.array([45, 50, 60, 65, 70, 75, 80, 90])

print("Mean: ", np.mean(marks))
print("Median", np.median(marks))
print("Mode: ", mode(marks))

print("Range: ", np.max(marks) - np.min(marks))
print("Population variance: ", np.var(marks))
print("Population Standard Deviation: ", np.std(marks))

Q1 = np.percentile(marks, 25)
Q3 = np.percentile(marks, 75)
print("25th percentile: ", Q1)
print("50th percentile: ", np.percentile(marks, 50))
print("75th percentile: ", Q3)

IQR = Q3 - Q1
print("IQR: ", IQR)

salaries = np.array([20000, 22000, 25000, 27000, 30000, 32000, 35000, 500000])
Q1 = np.percentile(salaries, 25)
Q3 = np.percentile(salaries, 75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = [
    value for value in salaries
    if value < lower or value > upper
]
print("Outliers: ", outliers)

A = np.array([10, 20, 30, 40, 50])
B = np.array([5, 15, 30, 45, 55])

mean_A = np.mean(A)
mean_B = np.mean(B)
print("Mean of A: ", mean_A)
print("Mean of B: ", mean_B)

std_dev_A = np.std(A)
std_dev_B = np.std(B)
print("Standard Deviation of A: ", std_dev_A)
print("Standard Deviation of B: ", std_dev_B)

if std_dev_B > std_dev_A:
    print("Dataset B has a greater spread because the standard deviation in greater than in Dataset A")
else:
    print("Dataset A has a greater spread because the standard deviation in greater than in Dataset B")