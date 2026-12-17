# Unit: 4
# Question: 4.3 - NumPy Sales Matrix Analyzer

import os

import numpy as np

FOLDER = os.path.dirname(os.path.abspath(__file__))
np.set_printoptions(suppress=True, linewidth=100)
rng = np.random.default_rng(42)

# 1D array of 120 values: daily sales of 4 stores over 30 days
data = rng.integers(1000, 5000, size=120).astype(float)
data[rng.choice(120, size=5, replace=False)] = -1  # simulated invalid entries

matrix = data.reshape(30, 4)

# Replace invalid values with the median of the valid values in that column
masked = np.ma.masked_less(matrix, 0)
medians = np.ma.median(masked, axis=0).filled(0)
clean = np.where(masked.mask, medians, matrix)  # medians broadcast across rows
print("Invalid values replaced:", np.ma.count_masked(masked))

# Same data as 3 periods x 10 days x 4 stores (the "weekly view")
periods = clean.reshape(3, 10, 4)

for name, axis in (("Column (store)", 0), ("Row (day)", 1)):
    print(f"\n{name}-wise statistics")
    print("Sum:   ", clean.sum(axis=axis))
    print("Mean:  ", clean.mean(axis=axis).round(2))
    print("Std:   ", clean.std(axis=axis).round(2))
    print("Argmax:", clean.argmax(axis=axis))

print("\nFirst week, all stores:\n", clean[:7])
print("\nStore 2, days 8-14:", clean[7:14, 1])
print("Period 2 of 3-D view:\n", periods[1])

threshold = np.percentile(clean, 90)
outliers = clean[clean > threshold]  # boolean indexing
print(f"\n90th percentile: {threshold:.2f}")
print("Outliers:", outliers)

share = clean / clean.sum(axis=1, keepdims=True) * 100  # broadcasting
with_tax = clean * np.array([1.05, 1.12, 1.18, 1.05])   # tax rate per store
print("\nPercentage share, first 5 days:\n", share[:5].round(2))
print("\nWith tax, first 5 days:\n", with_tax[:5].round(2))

header = "store1,store2,store3,store4"
for filename, array in (("sales_raw.csv", matrix), ("sales_clean.csv", clean)):
    np.savetxt(os.path.join(FOLDER, filename), array, delimiter=",",
               header=header, comments="", fmt="%.1f")
