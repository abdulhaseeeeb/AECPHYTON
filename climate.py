import numpy as np

temp = np.array([[22, 24, 21], [25, 26, 23], [19, 20, 18]])

temp[:, 2] = temp[:, 2] + 2
flat_temp = temp.flatten()
print("Updated Temperatures:\n", temp)
print("Flat Temperature Log:\n", flat_temp)