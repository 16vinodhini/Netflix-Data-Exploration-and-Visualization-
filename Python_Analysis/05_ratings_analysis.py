
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "netflix_cleaned.csv"

df = pd.read_csv(dataset_path)

# Handle missing ratings
df["rating"] = df["rating"].fillna("Not Rated")

# Count ratings
rating_counts = df["rating"].value_counts()

print("Netflix Content Ratings:")
print(rating_counts)

# Calculate percentages
rating_percentage = (rating_counts / len(df)) * 100

print("\nRating Percentages:")
print(rating_percentage.round(2))

# Visualize ratings
plt.figure(figsize=(12, 6))

sns.barplot(
    x=rating_counts.values,
    y=rating_counts.index
)

plt.title("Netflix Content Ratings Distribution")
plt.xlabel("Number of Titles")
plt.ylabel("Ratings")
plt.tight_layout()

plt.savefig(
    "ratings_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


