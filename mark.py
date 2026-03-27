import numpy as np

# 3 courses × 3 assessments
marks = np.array([
    [18, 20, 15],
    [22, 19, 17],
    [25, 23, 21]
])

# Step 1: Allocate bonus (double Assessment 2)
marks[:, 1] *= 2   # Column index 1 = Assessment 2

# Step 2: Convert to single-row report format
report = marks.reshape(1, -1)

print("Updated Marks (After Bonus):\n", marks)
print("Single Row Report Format:\n", report)