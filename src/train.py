import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
import joblib

# 1. Load data
df = pd.read_csv("data/churn.csv")

# 2. Remove customerID because it is only an ID
if "customerID" in df.columns:
    df = df.drop("customerID", axis=1)

# 3. Clean data
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df = df.dropna()

# 4. Split features and target
X = df.drop("Churn", axis=1)
y = df["Churn"].apply(lambda x: 1 if x == "Yes" else 0)

# 5. Identify column types
cat_cols = X.select_dtypes(include="object").columns
num_cols = X.select_dtypes(exclude="object").columns

# 6. Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols)
    ],
    remainder="passthrough"
)

# 7. Model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

# 8. Pipeline
clf = Pipeline([
    ("preprocessor", preprocessor),
    ("model", model)
])

# 9. Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 10. Train model
clf.fit(X_train, y_train)

# 11. Save model
os.makedirs("models", exist_ok=True)
joblib.dump(clf, "models/churn_model.pkl")

print("✅ Training complete. Model saved at models/churn_model.pkl")