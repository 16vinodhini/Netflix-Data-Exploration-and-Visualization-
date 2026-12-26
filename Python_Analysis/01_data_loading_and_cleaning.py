
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Netflix dataset
df = pd.read_csv("netflix_titles.csv")

# Display dataset information
print("Dataset Shape:", df.shape)
print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Fill missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")

# Clean date column
df["date_added"] = pd.to_datetime(
    df["date_added"].str.strip(),
    errors="coerce"
)

# Display cleaned dataset
print("\nCleaned Dataset Shape:", df.shape)
print("\nRemaining Missing Values:")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv("netflix_cleaned.csv", index=False)

print("\nData cleaning completed successfully!")


# Fix incorrect rating values stored as duration
invalid_ratings = ["66 min", "74 min", "84 min"]

mask = df["rating"].isin(invalid_ratings)

# Move incorrect values into duration
df.loc[mask, "duration"] = df.loc[mask, "rating"]

# Set invalid ratings as missing
df.loc[mask, "rating"] = pd.NA

# Fill missing ratings
df["rating"] = df["rating"].fillna("Not Rated")

# Fill missing duration values
df["duration"] = df["duration"].fillna("Unknown")

# Verify
print("Missing Ratings:", df["rating"].isnull().sum())
print("Missing Durations:", df["duration"].isnull().sum())
print("\nUpdated Rating Values:")
print(df["rating"].value_counts())
