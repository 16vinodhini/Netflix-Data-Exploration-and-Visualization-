
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("netflix_cleaned.csv")

sns.set_theme(style="whitegrid")

# 1. Movies vs TV Shows
type_counts = df["type"].value_counts()

plt.figure(figsize=(7, 5))
sns.barplot(x=type_counts.index, y=type_counts.values)
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.show()

# 2. Content added by year
df["year_added"] = pd.to_datetime(
    df["date_added"], errors="coerce"
).dt.year

year_counts = df["year_added"].value_counts().sort_index()

plt.figure(figsize=(10, 5))
year_counts.plot(kind="line", marker="o")
plt.title("Netflix Content Added by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.show()

# 3. Content distribution by type
plt.figure(figsize=(6, 6))
plt.pie(
    type_counts.values,
    labels=type_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Netflix Content Distribution")
plt.tight_layout()
plt.show()

# 4. Dataset summary
print("Total Titles:", len(df))
print("\nContent Type Counts:")
print(type_counts)

print("\nYearly Content Added:")
print(year_counts)

