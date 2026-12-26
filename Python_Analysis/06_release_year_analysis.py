
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "netflix_cleaned.csv"

df = pd.read_csv(dataset_path)

# Convert release year to numeric
df["release_year"] = pd.to_numeric(
    df["release_year"],
    errors="coerce"
)

df = df.dropna(subset=["release_year"])
df["release_year"] = df["release_year"].astype(int)

# Count titles by release year
release_year_counts = df["release_year"].value_counts().sort_index()

print("Content by Release Year:")
print(release_year_counts)

# Top 10 release years
top_years = df["release_year"].value_counts().head(10)

print("\nTop 10 Release Years:")
print(top_years)

# Visualize release-year trends
plt.figure(figsize=(12, 6))

sns.lineplot(
    x=release_year_counts.index,
    y=release_year_counts.values
)

plt.title("Netflix Content Distribution by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "release_year_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

