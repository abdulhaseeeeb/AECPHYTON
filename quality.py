import numpy as np
deviation = np.array([[1.2,5.3,2.1],[5.4,0.5,4.6],[2.3,8.1,7.7]])
averarge_deviation = np.mean(deviation)
capped_deviation = np.clip(deviation, 0, 5.0)
flat_log = capped_deviation.ravel()
print(f" Overall Average Deviation: {averarge_deviation:.2f}")
print("Capped Deviation:\n", capped_deviation)
print("Flat Log:\n", flat_log)