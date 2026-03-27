import numpy as np

# Rows = Employees, Columns = Projects
ratings = np.array([
    [4, 2, 3],
    [3, 5, 2],
    [2, 4, 5]
])

# Boost low ratings (<3) by adding 1
adjusted = np.where(ratings < 3, ratings + 1, ratings)

# Convert to single-row report
report = adjusted.flatten()

print("Adjusted Ratings:\n", adjusted)
print("Performance Report:\n", report)