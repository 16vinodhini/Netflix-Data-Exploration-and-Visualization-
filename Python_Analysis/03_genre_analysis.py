
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("netflix_cleaned.csv")

# Split multiple genres
genres = df["listed_in"].dropna().str.split(", ").explode()

# Count genre occurrences
genre_counts = genres.value_counts()

# Top 10 genres
top_10_genres = genre_counts.head(10)

# Display results
print("Top 10 Netflix Genres:")
print(top_10_genres)

# Visualize top 10 genres
plt.figure(figsize=(12, 6))
sns.barplot(
    x=top_10_genres.values,
    y=top_10_genres.index
)

plt.title("Top 10 Genres on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.tight_layout()
plt.show()

# Calculate genre percentage
genre_percentage = (
    top_10_genres / len(df) * 100
).round(2)

print("\nTop 10 Genre Percentages:")
print(genre_percentage)

