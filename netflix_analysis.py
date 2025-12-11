import pandas as pd
import matplotlib.pyplot as plt

# Dataset
df = pd.read_csv("netflix_titles.csv")

# Type count
print("Movies vs TV Shows:")
print(df["type"].value_counts())

# Common genres
genres = df["listed_in"].str.split(",").explode().value_counts().head(10)
print("\nTop Genres:")
print(genres)

# Add year column
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
df["year_added"] = df["date_added"].dt.year

added_per_year = df["year_added"].value_counts().sort_index()
print("\nContent Added Per Year:")
print(added_per_year)

# Plot genres
plt.figure(figsize=(8, 4))
genres.plot(kind="bar")
plt.title("Most Common Genres on Netflix")
plt.xlabel("Genre")
plt.ylabel("Count")
plt.tight_layout()
plt.show()
