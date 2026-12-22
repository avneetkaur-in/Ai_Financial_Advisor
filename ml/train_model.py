"""
==========================================================
AI Financial Advisor
Train Machine Learning Model
==========================================================
"""

import random
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor


# --------------------------------------------------
# Generate Sample Dataset
# --------------------------------------------------

data = []

for _ in range(1000):

    income = random.randint(20000, 200000)

    expense = random.randint(
        int(income * 0.30),
        int(income * 0.95)
    )

    investment = random.randint(
        0,
        int(income * 0.50)
    )

    savings = income - expense

    # Financial Health Score (Target)

    score = 50

    score += (savings / income) * 30

    score += (investment / income) * 20

    score = max(0, min(100, score))

    data.append([
        income,
        expense,
        investment,
        savings,
        round(score, 2)
    ])


df = pd.DataFrame(
    data,
    columns=[
        "income",
        "expense",
        "investment",
        "savings",
        "score"
    ]
)

# --------------------------------------------------
# Features & Target
# --------------------------------------------------

X = df[[
    "income",
    "expense",
    "investment",
    "savings"
]]

y = df["score"]

# --------------------------------------------------
# Scaling
# --------------------------------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# --------------------------------------------------
# Train/Test Split
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.2,
    random_state=42
)

# --------------------------------------------------
# Train Model
# --------------------------------------------------

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# --------------------------------------------------
# Save Model
# --------------------------------------------------

joblib.dump(model, "ml/model.pkl")

joblib.dump(scaler, "ml/scaler.pkl")

print("=" * 50)
print("Model Trained Successfully")
print("model.pkl created")
print("scaler.pkl created")
print("=" * 50)