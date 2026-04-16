import pandas as pd
import matplotlib.pyplot as plt

# load dataset
df = pd.read_csv('netflix_titles.csv')

# fill missing values
df = df.fillna('Unknown')

# convert date
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year

print("Data loaded successfully")


type_counts = df['type'].value_counts()

plt.figure()
plt.pie(type_counts, labels=type_counts.index, autopct='%1.1f%%')
plt.title("Movies vs TV Shows")
plt.savefig("chart1.png")


# -----------------------------
# 2. Top Countries
# -----------------------------
top_countries = df['country'].value_counts().head(10)

plt.figure()
top_countries.plot(kind='barh')
plt.title("Top Countries")
plt.xlabel("Number of Titles")
plt.savefig("chart2.png")


# -----------------------------
# 3. Content Growth
# -----------------------------
yearly = df['year_added'].value_counts().sort_index()

plt.figure()
plt.plot(yearly.index, yearly.values)
plt.title("Content Growth Over Time")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.savefig("chart3.png")


# -----------------------------
# 4. Ratings
# -----------------------------
ratings = df['rating'].value_counts().head(10)

plt.figure()
ratings.plot(kind='bar')
plt.title("Top Ratings")
plt.savefig("chart4.png")


# -----------------------------
# 5. Genres
# -----------------------------
genres = df['listed_in'].str.split(', ').explode()
top_genres = genres.value_counts().head(10)

plt.figure()
top_genres.plot(kind='barh')
plt.title("Top Genres")
plt.savefig("chart5.png")
