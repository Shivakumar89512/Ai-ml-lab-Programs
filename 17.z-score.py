import numpy as np
from scipy import stats

# Sample data
data = np.array([10, 12, 14, 15, 16, 18, 20, 22, 24, 100])

# Calculate Z-scores
z_scores = stats.zscore(data)

# Find outliers
outliers = data[np.abs(z_scores) > 3]

print("Z-scores:", z_scores)
print("Outliers:", outliers)

