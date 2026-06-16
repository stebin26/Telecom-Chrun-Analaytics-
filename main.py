from scripts.utils import (
    load_dataset,
    dataset_shape,
    missing_values,
    duplicate_count
)


# Load dataset
df = load_dataset(
    "data/raw/telecom_raw.csv"
)


# Dataset Shape
print("\nDataset Shape:")
print(
    dataset_shape(df)
)


# Missing Values
print("\nMissing Values:")
print(
    missing_values(df)
)


# Duplicate Rows
print("\nDuplicate Rows:")
print(
    duplicate_count(df)
)


print("\nProject execution completed successfully.")