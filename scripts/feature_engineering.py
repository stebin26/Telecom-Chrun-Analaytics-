import pandas as pd
from sklearn.preprocessing import LabelEncoder


# Load cleaned dataset
df = pd.read_csv(
    "data/processed/telecom_cleaned.csv"
)



# Tenure Group Feature

df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[0, 12, 24, 48, 72],
    labels=[
        "0-1 Year",
        "1-2 Years",
        "2-4 Years",
        "4-6 Years"
    ]
)


# Monthly Charge Category

df["ChargeCategory"] = pd.cut(
    df["MonthlyCharges"],
    bins=[0, 35, 70, 120],
    labels=[
        "Low",
        "Medium",
        "High"
    ]
)


# Convert category columns to string
df["TenureGroup"] = df["TenureGroup"].astype(str)
df["ChargeCategory"] = df["ChargeCategory"].astype(str)


# Encode Categorical Features

label_encoder = LabelEncoder()

categorical_columns = df.select_dtypes(
    include=["object", "string"]
).columns


for col in categorical_columns:
    df[col] = label_encoder.fit_transform(
        df[col]
    )


# Save featured dataset
df.to_csv(
    "data/processed/telecom_featured.csv",
    index=False
)


print("Feature engineering completed successfully.")