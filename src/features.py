def feature_engineering(df):
    df = df.copy()

    # Create simple business features
    if "tenure" in df.columns and "MonthlyCharges" in df.columns:
        df["charge_per_tenure"] = df["MonthlyCharges"] / (df["tenure"] + 1)

    return df