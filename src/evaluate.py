import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, roc_auc_score, classification_report

# 1. Load data
df = pd.read_csv("data/churn.csv")

# 2. Remove customerID because training also removed it
if "customerID" in df.columns:
    df = df.drop("customerID", axis=1)

# 3. Clean data same as train.py
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df = df.dropna()

# 4. Split features and target
X = df.drop("Churn", axis=1)
y = df["Churn"].apply(lambda x: 1 if x == "Yes" else 0)

# 5. Same train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 6. Load trained model
model = joblib.load("models/churn_model.pkl")

# 7. Predict
pred = model.predict(X_test)
proba = model.predict_proba(X_test)[:, 1]

# 8. Print results
print("Accuracy:", accuracy_score(y_test, pred))
print("AUC:", roc_auc_score(y_test, proba))
print("\nClassification Report:")
print(classification_report(y_test, pred))