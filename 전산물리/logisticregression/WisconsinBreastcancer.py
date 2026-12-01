import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


# 1. Load the breast cancer dataset
br_cancer = load_breast_cancer()

print(br_cancer['DESCR'])
print(br_cancer.feature_names)
print(br_cancer.target_names)


# 2. Convert data to pandas DataFrame
x = pd.DataFrame(
    br_cancer.data,
    columns=br_cancer.feature_names
)

# Target 변경: malignant = 1, benign = 0 (1이 악성, 0이 양성)
y = pd.Series(1 - br_cancer.target)

print(x.head())

# 3. Split data into train and test sets
x_train, x_test, y_train, y_test = train_test_split(
    x, y,
    test_size=0.3,
    random_state=1234,
    stratify=y
)

# 4. Scale the data (30 features)
scaler = StandardScaler()

x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.transform(x_test)


# Figure 1: Original data

plt.figure()
plt.scatter(x['worst concave points'], y, alpha=0.5, label='Data points')
plt.ylabel('malignant (1) or benign (0)', fontsize=12)
plt.xlabel('worst concave points', fontsize=12)
plt.title('Breast Cancer Diagonsis vs. Worst Concave Points')

plt.yticks([0,1])
plt.legend()
plt.grid(alpha=0.3)
plt.show()

# Figure 2: Sigmoid function

def sigmoid(x):
    return 1 / (1+ np.exp(-x))
x_sigmoid = np.arange(-10., 10., 0.2)
sig = sigmoid(x_sigmoid)

plt.figure()
plt.plot(x_sigmoid, sig)

plt.title('Sigmoid Function')
plt.axhline(0.5, color='gray', linestyle='--')
plt.axvline(0, color='gray', linestyle='--')
plt.grid(alpha=0.3)
plt.show()

# 5. Logistic regression model
model = LogisticRegression(solver='lbfgs', max_iter=1000).fit(x_train_scaled, y_train)
# 'lbfgs'는 'Limitted-memory Broyden-Fletcher-Goldfarb-Shanno (L-BFGS)" 알고리즘
# 효율적이고 대규모 데이터셋에서도 빠르게 동작하는 알고리즘. 기본적으로 사용되는 옵션 중 하나
# x_train 데이터는 **StandardScaler**를 사용해 정규화(평균 0, 표준편차 1로 변환)됨

# Define X and y
X = x[['worst concave points']].values # Select feature and reshape
y = y.values

# Scale X
X_scaled = scaler.fit_transform(X)

# Train logistic regression on single feature
logreg = LogisticRegression(C=1000, max_iter=1000)
logreg.fit(X_scaled, y)

# Create example DataFrame
example_df = pd.DataFrame({
    'worst_concave_points': X.flatten(),
    'diagnosis': y
})
# X.flatten()을 통해 'worst_concave_points' 데이터를 1차원 배열로 변환

# Add logistic regression predictions
example_df['logistic_preds'] = logreg.predict_proba(X_scaled)[:, 1] # Extract probabilities for class 1
example_df = example_df.sort_values(by='worst_concave_points')

# sort_values를 통해 'worst_concave_points' 데이터를 오름차순으로 정렬

# 6. Plot logistic regression predictions
plt.scatter(example_df['worst_concave_points'], example_df['diagnosis'], label='Data points')
plt.plot(example_df['worst_concave_points'], example_df['logistic_preds'], color='red', label='Logistic Regression')
plt.ylabel('malignnant (1) or benign (0)', fontsize=12)
plt.xlabel('worst concave points', fontsize=12)
plt.title('Logistic Regression Predictions')
plt.legend()
plt.show()

# 학습된 모델로 예측값 생성
y_pred = model.predict(x_test_scaled) # 테스트 데이터에 대한 클래스 예측

# 모델의 정확도 평가
accuracy = model.score(x_test_scaled, y_test) # 정확도 계산
print(f"Model accuracy: {accuracy:.2f}")