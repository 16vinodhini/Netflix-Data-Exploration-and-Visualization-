
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("netflix_cleaned.csv")

# Convert release_year to numeric
df["release_year"] = pd.to_numeric(
    df["release_year"], errors="coerce"
)

# Remove missing release years
release_data = df.dropna(subset=["release_year"]).copy()

release_data["release_year"] = (
    release_data["release_year"].astype(int)
)

# Count titles by release year
year_counts = release_data["release_year"].value_counts().sort_index()

# Display top 10 release years
top_years = year_counts.sort_values(
    ascending=False
).head(10)

print("Top 10 Release Years:")
print(top_years)

# Visualize content trends
plt.figure(figsize=(12, 6))

sns.lineplot(
    x=year_counts.index,
    y=year_counts.values
)

plt.title("Netflix Content Distribution by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.show()

# Movies and TV Shows by release year
type_year = release_data.groupby(
    ["release_year", "type"]
).size().unstack(fill_value=0)

type_year.plot(figsize=(12, 6))

plt.title("Movies and TV Shows by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.show()

