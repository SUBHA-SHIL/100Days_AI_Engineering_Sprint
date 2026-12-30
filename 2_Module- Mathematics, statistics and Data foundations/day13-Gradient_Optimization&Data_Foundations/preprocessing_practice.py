import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# 1 & 2. Create a DataFrame with at least 3 numerical columns and missing values (NaN)
data = {
    "age": [22, 25, np.nan, 35, 52],
    "salary": [32000, 45000, 50000, np.nan, 120000],
    "experience_years": [1, 3, 4, 10, 25]
}
df = pd.DataFrame(data)

print("--- 1. Original DataFrame (with Missing Values) ---")
print(df, "\n")

# 3. Handle missing numerical values using median imputation
# (In a real ML workflow, fit the imputer on training data only to prevent data leakage)
imputer = SimpleImputer(strategy="median")
df_imputed = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)

print("--- 2. After Median Imputation ---")
print(df_imputed, "\n")

# 4. Apply MinMaxScaler (scales features to [0, 1])
minmax_scaler = MinMaxScaler()
df_minmax = pd.DataFrame(minmax_scaler.fit_transform(df_imputed), columns=df.columns)

# 5. Apply StandardScaler (centers around mean = 0, std = 1)
standard_scaler = StandardScaler()
df_standard = pd.DataFrame(standard_scaler.fit_transform(df_imputed), columns=df.columns)

# 6. Print and compare the results
print("--- 3. MinMaxScaler Results ---")
print(df_minmax.round(4), "\n")

print("--- 4. StandardScaler Results ---")
print(df_standard.round(4))
