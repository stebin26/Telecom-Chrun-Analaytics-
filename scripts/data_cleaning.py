import pandas as pd


# Load dataset
df = pd.read_csv("data/raw/telecom_raw.csv")


# Remove customerID column
if "customerID" in df.columns:
    df.drop("customerID", axis=1, inplace=True)


# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)


# Fill missing values
df["TotalCharges"].fillna(df["TotalCharges"].median(), inplace=True)


# Remove duplicate rows
df.drop_duplicates(inplace=True)


# Convert Yes/No columns to 1/0
yes_no_columns = [
    "Partner",
    "Dependents",
    "PhoneService",
    "PaperlessBilling",
    "Churn"
]

for col in yes_no_columns:
    if col in df.columns:
        df[col] = df[col].map({
            "Yes": 1,
            "No": 0
        })


# Save cleaned dataset
df.to_csv(
    "data/processed/telecom_cleaned.csv",
    index=False
)


print("Data cleaning completed successfully.")