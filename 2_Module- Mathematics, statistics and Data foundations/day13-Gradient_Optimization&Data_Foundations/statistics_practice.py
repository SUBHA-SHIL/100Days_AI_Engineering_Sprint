import numpy as np

# 1. Create two arrays representing study hours and test scores
study_hours = np.array([2, 4, 6, 8, 10])
test_scores = np.array([55, 65, 75, 85, 95])

# 2. Calculate their means
mean_hours = np.mean(study_hours)
mean_scores = np.mean(test_scores)

# 3. Calculate their sample covariance matrix using np.cov()
# (np.cov uses ddof=1 by default, which computes sample covariance)
cov_matrix = np.cov(study_hours, test_scores)

# 4. Calculate their correlation matrix using np.corrcoef()
corr_matrix = np.corrcoef(study_hours, test_scores)

# 5. Print the Pearson correlation coefficient
pearson_r = corr_matrix[0, 1]

print("--- Dataset 1: Positive Relationship (Study Hours vs. Test Scores) ---")
print(f"Mean Study Hours: {mean_hours:.2f}")
print(f"Mean Test Scores: {mean_scores:.2f}\n")
print("Sample Covariance Matrix:")
print(cov_matrix, "\n")
print("Correlation Matrix:")
print(corr_matrix, "\n")
print(f"Pearson Correlation Coefficient (r): {pearson_r:.4f}\n")

# 6. Create a second dataset with a negative relationship and compare its correlation
missed_classes = np.array([1, 3, 5, 7, 9])
exam_scores = np.array([92, 80, 72, 60, 51])

neg_corr_matrix = np.corrcoef(missed_classes, exam_scores)
neg_pearson_r = neg_corr_matrix[0, 1]

print("--- Dataset 2: Negative Relationship (Missed Classes vs. Exam Scores) ---")
print("Correlation Matrix:")
print(neg_corr_matrix, "\n")
print(f"Pearson Correlation Coefficient (r): {neg_pearson_r:.4f}")
