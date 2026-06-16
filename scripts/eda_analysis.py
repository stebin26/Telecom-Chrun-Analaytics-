import pandas as pd
import matplotlib.pyplot as plt


# Load cleaned dataset
df = pd.read_csv("data/processed/telecom_cleaned.csv")


# Churn Distribution

churn_counts = df["Churn"].value_counts()

plt.figure(figsize=(6, 4))
plt.bar(
    churn_counts.index.astype(str),
    churn_counts.values
)

plt.title("Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Customer Count")

plt.savefig(
    "visuals/charts/churn_distribution.png"
)

plt.close()


# Contract Type Analysis

contract_counts = df.groupby(
    "Contract"
)["Churn"].mean()

plt.figure(figsize=(6, 4))
plt.bar(
    contract_counts.index,
    contract_counts.values
)

plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Average Churn Rate")

plt.savefig(
    "visuals/charts/contract_analysis.png"
)

plt.close()


# Monthly Charges Analysis

plt.figure(figsize=(6, 4))

plt.hist(
    df["MonthlyCharges"],
    bins=30
)

plt.title("Monthly Charges Distribution")
plt.xlabel("Monthly Charges")
plt.ylabel("Frequency")

plt.savefig(
    "visuals/charts/monthly_charges_distribution.png"
)

plt.close()


print("EDA analysis completed successfully.")