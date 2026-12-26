
import pandas as pd
from pathlib import Path

# Set project paths
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "netflix.csv"

# Load dataset
df = pd.read_csv(dataset_path)

print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
df.info()

# Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Check duplicates
print("\nDuplicate Records:", df.duplicated().sum())

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Handle missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")

# Correct misplaced duration values
invalid_ratings = ["66 min", "74 min", "84 min"]

mask = df["rating"].isin(invalid_ratings)

df.loc[mask, "duration"] = df.loc[mask, "rating"]
df.loc[mask, "rating"] = pd.NA

# Fill missing ratings and durations
df["rating"] = df["rating"].fillna("Not Rated")
df["duration"] = df["duration"].fillna("Unknown")

# Clean date column
df["date_added"] = df["date_added"].astype("string").str.strip()
df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)

# Check missing values after cleaning
print("\nRemaining Missing Values:")
print(df.isnull().sum())

# Display rating counts
print("\nUpdated Rating Values:")
print(df["rating"].value_counts())

print("\nMissing Ratings:", df["rating"].isnull().sum())
print("Missing Durations:", df["duration"].isnull().sum())

# Save cleaned dataset
cleaned_path = project_folder / "Dataset" / "netflix_cleaned.csv"

df.to_csv(cleaned_path, index=False)

print("\nFinal data cleaning completed successfully!")
print("Cleaned dataset saved at:", cleaned_path)

