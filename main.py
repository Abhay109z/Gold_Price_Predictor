import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn import metrics
import pickle

# 1. Load Data
gold_data = pd.read_csv('gld_price_data.csv')

# 2. Basic EDA & Cleaning
print(f"Dataset Loaded. Shape: {gold_data.shape}")
# Checking for missing values
if gold_data.isnull().values.any():
    gold_data = gold_data.dropna()

# 3. Splitting Features and Target
X = gold_data.drop(['Date', 'GLD'], axis=1)
Y = gold_data['GLD']

# 4. Train/Test Split
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=2)

# 5. Model Training
model = RandomForestRegressor(n_estimators=100)
model.fit(X_train, Y_train)

# 6. Evaluation
test_data_prediction = model.predict(X_test)
error_score = metrics.r2_score(Y_test, test_data_prediction)
print(f"Model Training Complete. Accuracy (R2 Score): {error_score:.4f}")

# 7. Model Persistence
filename = 'gold_model.sav'
pickle.dump(model, open(filename, 'wb'))
print(f"Success! Model saved as {filename}")

# 8. Visualization
plt.figure(figsize=(10,5))
plt.plot(list(Y_test), color='blue', label='Actual Value', alpha=0.6)
plt.plot(test_data_prediction, color='green', label='Predicted Value', alpha=0.6)
plt.title('Performance Check: Actual vs Predicted')
plt.legend()
plt.show()