
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "netflix_cleaned.csv"

df = pd.read_csv(dataset_path)

# Handle missing countries
df["country"] = df["country"].fillna("Unknown")

# Split and expand countries
countries = df["country"].str.split(",").explode().str.strip()

# Remove Unknown values
countries = countries[countries != "Unknown"]

# Count countries
country_counts = countries.value_counts()

print("Top 10 Netflix Countries:")
print(country_counts.head(10))

# Calculate percentage of total titles
country_percentage = (country_counts / len(df)) * 100

print("\nTop 10 Country Percentages:")
print(country_percentage.head(10).round(2))

# Visualize top 10 countries
plt.figure(figsize=(12, 6))

sns.barplot(
    x=country_counts.head(10).values,
    y=country_counts.head(10).index
)

plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Countries")
plt.tight_layout()

plt.savefig(
    "top_10_countries.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

