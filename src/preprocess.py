import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df


def clean_data(df):
    df = df.copy()

    # Convert TotalCharges safely
    if "TotalCharges" in df.columns:
        df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

    df = df.dropna()

    # Remove customer ID if exists
    if "customerID" in df.columns:
        df = df.drop("customerID", axis=1)

    return df