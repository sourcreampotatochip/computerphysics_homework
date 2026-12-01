import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# X represent the size of a tumor in centimeters.
X = np.array([3.78, 2.44, 2.09, 0.14, 1.72, 1.65, 4.92, 4.37, 4.96, 4.52, 3.69, 5.88]).reshape(-1, 1)

# Y represents whether or not the tumor is cancerous (0 for "No", 1 for "Yes")
y = np.array([0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

# Standardize the feature
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train logistic regression on single feature
logreg = LogisticRegression(solver='lbfgs', max_iter=1000, C=1000)
logreg.fit(X_scaled, y)

# Generate prediction probabiliteis for plotting
X_range = np.linspace(X_scaled.min(), X_scaled.max(), 100).reshape(-1, 1)
y_prob = logreg.predict_proba(X_range)[:, 1] # Probabilities for class 1

# Plot the data points and logistic regression curve
plt.scatter(X_scaled, y, label='Data points', alpha=0.7)
plt.plot(X_range, y_prob, color='red', label='Logistic Regression', linewidth=2)
plt.ylabel('Cancer (1) or Not (0)', fontsize=12)
plt.xlabel('Tumor Size (scaled)', fontsize=12)
plt.title('Logistic Regression Predixtions', fontsize=14)
plt.legend()
plt.show()

# Predict if tumor is cancerous where the size is 3.46 cm
size_to_predict = np.array([3.46]).reshape(-1,1)
size_to_predict_scaled = scaler.transform(size_to_predict)
predicted = logreg.predict(size_to_predict_scaled)
print(f"Prediction for tumor size 3.46 cm: {predicted[0]} (0=Not Cancerous, 1=Cancerous)")