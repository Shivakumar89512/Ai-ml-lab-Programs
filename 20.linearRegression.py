import numpy as np
from sklearn.linear_model import LinearRegression

# House size (feature) and price (target)
X = np.array([[500], [800], [1000], [1200], [1500]])
y = np.array([50, 80, 100, 120, 150])

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict price for a new house
new_house_size = np.array([[1100]])
predicted_price = model.predict(new_house_size)

print("Predicted house price:", predicted_price[0], "Lakhs")
