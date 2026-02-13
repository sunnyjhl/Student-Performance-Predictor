"""
Student Performance Predictor - ML Model Training Script
This script trains a machine learning model to predict student performance
and saves it as a pickle file for later use.
"""

import os
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# Generate synthetic training data for student performance
# Features: study_hours, previous_score, attendance, sleep_hours, extracurricular, homework_hours
# Target: final_score (predicted performance)

np.random.seed(42)
n_samples = 1000

# Generate features
study_hours = np.random.uniform(0.5, 12, n_samples)
previous_score = np.random.uniform(30, 100, n_samples)
attendance = np.random.uniform(50, 100, n_samples)
sleep_hours = np.random.uniform(4, 10, n_samples)
extracurricular = np.random.uniform(0, 15, n_samples)
homework_hours = np.random.uniform(1, 20, n_samples)

# Generate target variable (final score) with some realistic relationships
# Higher study hours, previous score, attendance -> higher final score
# Too much extracurricular activities can slightly reduce scores
# Optimal sleep hours (7-8) lead to better performance

final_score = (
    15 +  # base score
    3.5 * study_hours +  # study hours have positive impact
    0.45 * previous_score +  # previous score is strong predictor
    0.25 * attendance +  # attendance matters
    1.5 * sleep_hours +  # sleep is important
    -0.8 * extracurricular +  # too much extracurricular can reduce study time
    0.6 * homework_hours +  # doing homework helps
    np.random.normal(0, 5, n_samples)  # random noise
)

# Clip scores to valid range (0-100)
final_score = np.clip(final_score, 0, 100)

# Create feature matrix
X = np.column_stack([
    study_hours,
    previous_score,
    attendance,
    sleep_hours,
    extracurricular,
    homework_hours
])

# Create target vector
y = final_score

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# Train multiple models and pick the best one
print("Training Student Performance Predictor Model...")
print("=" * 50)

# Model 1: Linear Regression
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)
lr_pred = lr_model.predict(X_test)
lr_rmse = np.sqrt(mean_squared_error(y_test, lr_pred))
lr_r2 = r2_score(y_test, lr_pred)

print(f"Linear Regression - RMSE: {lr_rmse:.2f}, R² Score: {lr_r2:.4f}")

# Model 2: Random Forest
rf_model = RandomForestRegressor(
    n_estimators=100, random_state=42, max_depth=10)
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)
rf_rmse = np.sqrt(mean_squared_error(y_test, rf_pred))
rf_r2 = r2_score(y_test, rf_pred)

print(f"Random Forest - RMSE: {rf_rmse:.2f}, R² Score: {rf_r2:.4f}")

# Pick the best model based on R² score
if rf_r2 >= lr_r2:
    best_model = rf_model
    model_name = "Random Forest"
    print(f"\nSelected Model: {model_name} (R² = {rf_r2:.4f})")
else:
    best_model = lr_model
    model_name = "Linear Regression"
    print(f"\nSelected Model: {model_name} (R² = {lr_r2:.4f})")

# Save the model to the backend directory
model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
with open(model_path, 'wb') as f:
    pickle.dump(best_model, f)

print(f"\nModel saved to: {model_path}")

# Feature importance (for Random Forest)
if model_name == "Random Forest":
    feature_names = ['study_hours', 'previous_score', 'attendance',
                     'sleep_hours', 'extracurricular', 'homework_hours']
    print("\nFeature Importance:")
    for name, importance in sorted(zip(feature_names, best_model.feature_importances_),
                                   key=lambda x: x[1], reverse=True):
        print(f"  {name}: {importance:.4f}")

print("\n" + "=" * 50)
print("Model training complete!")
