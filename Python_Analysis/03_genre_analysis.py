
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "netflix_cleaned.csv"

df = pd.read_csv(dataset_path)

# Split and expand genres
df["listed_in"] = df["listed_in"].fillna("Unknown")

genres = df["listed_in"].str.split(",").explode().str.strip()

# Count genres
genre_counts = genres.value_counts()

print("Top 10 Netflix Genres:")
print(genre_counts.head(10))

# Calculate percentage of total titles
genre_percentage = (genre_counts / len(df)) * 100

print("\nTop 10 Genre Percentages:")
print(genre_percentage.head(10).round(2))

# Visualize top 10 genres
plt.figure(figsize=(12, 6))

sns.barplot(
    x=genre_counts.head(10).values,
    y=genre_counts.head(10).index
)

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genres")
plt.tight_layout()

plt.savefig(
    "top_10_genres.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

