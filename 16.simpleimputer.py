from sklearn.impute import SimpleImputer
import numpy as np

data = np.array([ [10, 2], [15, np.nan], [np.nan, 4],[20, 5]])

print("Original data:")
print(data)

imputer = SimpleImputer(strategy='mean')
imputed_data = imputer.fit_transform(data)

print("\nData after imputation:")
print(imputed_data)
