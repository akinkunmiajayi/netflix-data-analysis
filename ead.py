
import pandas as pd



df = pd.read_csv('netflix_titles.csv')  

print("=" * 55)
print("         NETFLIX DATASET — EDA REPORT")
print("=" * 55)




print("\n STEP 1: Dataset Shape (Rows, Columns)")
print(f"   The dataset has {df.shape[0]} rows and {df.shape[1]} columns.")

print("\n STEP 2: Column Names & Data Types")
print(df.dtypes)

print("\n STEP 3: First 5 Rows")
print(df.head())




print("\n  Missing Values Per Column")
missing = df.isnull().sum()
missing_pct = (missing / len(df) * 100).round(2)
missing_df = pd.DataFrame({'Missing Count': missing, 'Missing %': missing_pct})
print(missing_df[missing_df['Missing Count'] > 0])

df = df.fillna({
    'director': 'Unknown',
    'cast': 'Unknown',
    'country': 'Unknown',
    'rating': 'Not Rated',
    'duration': 'Unknown'
})

print("\n Missing values have been filled.")




df['date_added'] = pd.to_datetime(df['date_added'].str.strip(), errors='coerce')
df['year_added'] = df['date_added'].dt.year
df['month_added'] = df['date_added'].dt.month

movies_df = df[df['type'] == 'Movie'].copy()
movies_df['duration_mins'] = pd.to_numeric(movies_df['duration'].str.extract(r'(\d+)')[0], errors='coerce')

tvshows_df = df[df['type'] == 'TV Show'].copy()
tvshows_df['num_seasons'] = pd.to_numeric(tvshows_df['duration'].str.extract(r'(\d+)')[0], errors='coerce')




print("\n" )
print("Q1: Content Type Distribution")
print("=" * 55)
type_counts = df['type'].value_counts()
print(type_counts)
print(f"\n    Netflix has more Movies ({type_counts['Movie']}) than TV Shows ({type_counts['TV Show']}).")
print(f"    Movies make up {round(type_counts['Movie']/len(df)*100, 1)}% of all content.")


print("\n" )
print("Q2: Top 10 Content-Producing Countries")
print("=" * 55)
top_countries = df[df['country'] != 'Unknown']['country'].value_counts().head(10)
print(top_countries)
print("\n    The United States dominates Netflix content production.")
print("    India ranks 2nd, showing strong Bollywood/OTT presence.")


print("\n" )
print("Q3: Content Added Per Year")
print("=" * 55)
yearly = df['year_added'].value_counts().sort_index()
print(yearly)
print("\n    Netflix saw its biggest content surge between 2016 and 2020.")
print("    Growth slowed slightly in 2021 (possibly due to COVID-19 production delays).")


print("\n" )
print("Q4: Top Content Ratings")
print("=" * 55)
ratings = df['rating'].value_counts().head(10)
print(ratings)
print("\n    TV-MA (Mature Audiences) is the most common rating on Netflix.")
print("    This suggests Netflix heavily targets adult viewers.")


print("\n" )
print("Q5: Top 10 Most Common Genres")
print("=" * 55)
all_genres = df['listed_in'].str.split(', ').explode()
top_genres = all_genres.value_counts().head(10)
print(top_genres)
print("\n    International Movies, Dramas, and Comedies are the top genres.")


print("\n" )
print("Q6: Movie Duration Statistics (in Minutes)")
print("=" * 55)
print(movies_df['duration_mins'].describe())
print(f"\n    Average Netflix movie is about {round(movies_df['duration_mins'].mean())} minutes long.")
print(f"    Shortest movie: {int(movies_df['duration_mins'].min())} mins | Longest: {int(movies_df['duration_mins'].max())} mins.")


print("\n" )
print("Q7: TV Show Seasons Statistics")
print("=" * 55)
print(tvshows_df['num_seasons'].describe())
print(f"\n    Most TV Shows on Netflix have only 1 season.")
print(f"   This may indicate many shows are cancelled early or are limited series.")




print("\n")
print("         SUMMARY OF KEY EDA FINDINGS")
print("=" * 55)
print("""
1. Netflix has 8,807 titles — 70% Movies, 30% TV Shows.
2. The US, India, and UK are the top content producers.
3. Content growth peaked between 2016–2020.
4. Most content is rated TV-MA — platform targets adults.
5. International Movies, Dramas & Comedies dominate genres.
6. Average movie length is ~99 minutes.
7. Most TV Shows run for just 1 season.
""")

