
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("netflix_cleaned.csv")

# Split multiple countries
countries = df["country"].dropna().str.split(", ").explode()

# Remove Unknown values
countries = countries[countries != "Unknown"]

# Count content by country
country_counts = countries.value_counts()

# Top 10 countries
top_10_countries = country_counts.head(10)

# Display results
print("Top 10 Countries by Netflix Content:")
print(top_10_countries)

# Visualize top 10 countries
plt.figure(figsize=(12, 6))
sns.barplot(
    x=top_10_countries.values,
    y=top_10_countries.index
)

plt.title("Top 10 Countries by Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()
plt.show()

# Country percentage
country_percentage = (
    top_10_countries / len(df) * 100
).round(2)

print("\nCountry Percentages:")
print(country_percentage)

