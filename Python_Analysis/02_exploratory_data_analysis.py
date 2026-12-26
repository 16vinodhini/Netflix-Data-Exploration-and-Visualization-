
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "netflix_cleaned.csv"

df = pd.read_csv(dataset_path)

# 1. Movies vs TV Shows
type_counts = df["type"].value_counts()

print("Movies vs TV Shows:")
print(type_counts)

plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="type")
plt.title("Movies vs TV Shows Distribution")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.savefig("content_distribution.png", dpi=300, bbox_inches="tight")
plt.show()

# 2. Content Added by Year
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
df["year_added"] = df["date_added"].dt.year

year_counts = df["year_added"].value_counts().sort_index()

print("\nContent Added by Year:")
print(year_counts)

plt.figure(figsize=(10, 5))
year_counts.plot(kind="line", marker="o")
plt.title("Netflix Content Added by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.grid(True)
plt.savefig("content_added_by_year.png", dpi=300, bbox_inches="tight")
plt.show()

# 3. Movies vs TV Shows Percentage
type_percentage = df["type"].value_counts(normalize=True) * 100

print("\nContent Type Percentage:")
print(type_percentage.round(2))

plt.figure(figsize=(7, 5))
plt.pie(
    type_counts,
    labels=type_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Movies and TV Shows Percentage")
plt.savefig("content_type_percentage.png", dpi=300, bbox_inches="tight")
plt.show()


