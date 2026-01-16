import numpy as np

data = np.array([10,12,14,15,16,18,20,22,24])

min_val = data.min()
max_val = data.max()

normalized_data = (data - min_val) / (max_val - min_val)

print("Min-Max Normalized Data:", normalized_data)