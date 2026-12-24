# Day 3 (first half) - Task 1 : NumPy arrays
# name : <Abinesh k>

import numpy as np

# 4 students x 3 subjects
marks = np.array([[70, 80, 90],
                  [60, 75, 85],
                  [88, 92, 79],
                  [55, 65, 70]])

# ---- basic info about the array ----
print("Shape:", marks.shape)
print("dtype:", marks.dtype)      # int64 or int32 depending on the computer
print("Size:", marks.size)        # total number of values = 4 * 3

# ---- slicing: first two students, last subject only ----
# [rows, columns]  ->  :2 means rows 0 and 1,  -1 means the last column
print("First 2 students, last subject:", marks[:2, -1])

# ---- averages ----
# axis=1 collapses the columns -> one average per student (per row)
# axis=0 collapses the rows    -> one average per subject (per column)
student_avg = marks.mean(axis=1)
subject_avg = marks.mean(axis=0)
print("Student averages:", np.round(student_avg, 2))
print("Subject averages:", np.round(subject_avg, 2))

# ---- broadcasting: the single number 5 gets stretched over every cell ----
with_grace = marks + 5
print("After 5 grace marks:\n", with_grace)

# ---- weighted score: each subject has a different importance ----
weights = np.array([0.3, 0.3, 0.4])
weighted = marks @ weights        # same as np.dot(marks, weights)
print("Weighted scores:", np.round(weighted, 2))

# ---- reshape: 12 numbers laid out as 3 rows x 4 columns ----
grid = np.arange(12).reshape(3, 4)
print("Reshaped 0..11 into 3x4:\n", grid)