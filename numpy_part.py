import numpy as np
import pandas as pd

SUBJECTS = ["Math", "Python", "Statistics", "DBMS", "English"]

# 1. Convert the 5 subject columns into a 2D NumPy array
df = pd.read_csv("cleaned_students.csv")
marks = df[SUBJECTS].to_numpy()

print("Shape:", marks.shape)
print("Dimensions:", marks.ndim)
print("Total elements:", marks.size)
print("First 3 rows:\n", marks[:3])

# 2. Reshape: same 2500 numbers, arranged differently
reshaped = marks.reshape(250, 10)
print("\nReshaped:", reshaped.shape)

# 3. Mean, max, min by axis
print("\nPer subject (axis=0, down the columns):")
print("Mean:", marks.mean(axis=0).round(2))
print("Max: ", marks.max(axis=0))
print("Min: ", marks.min(axis=0))

print("\nPer student (axis=1, across the row), first 5:")
print("Mean:", marks.mean(axis=1)[:5].round(2))
print("Max: ", marks.max(axis=1)[:5])
print("Min: ", marks.min(axis=1)[:5])

# 4. Broadcasting: add 5 grace marks to every mark, cap at 100
boosted = np.minimum(marks + 5, 100)
print("\nAfter 5 grace marks (first 3 rows):\n", boosted[:3])
print("Subject means after grace:", boosted.mean(axis=0).round(2))
print("Marks that hit the cap of 100:", (boosted == 100).sum())