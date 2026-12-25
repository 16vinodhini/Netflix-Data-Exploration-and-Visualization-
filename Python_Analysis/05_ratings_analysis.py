
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("netflix_cleaned.csv")

# Count ratings
rating_counts = df["rating"].value_counts()

# Display rating counts
print("Netflix Content Ratings:")
print(rating_counts)

# Visualize ratings distribution
plt.figure(figsize=(12, 6))

sns.barplot(
    x=rating_counts.index,
    y=rating_counts.values
)

plt.title("Netflix Content Ratings Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Calculate rating percentages
rating_percentage = (
    rating_counts / len(df) * 100
).round(2)

print("\nRating Percentages:")
print(rating_percentage)

