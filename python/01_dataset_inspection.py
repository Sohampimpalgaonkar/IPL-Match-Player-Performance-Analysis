import pandas as pd

deliveries = pd.read_csv("data/raw/deliveries.csv")
matches = pd.read_csv("data/raw/matches.csv")
movies = pd.read_csv("data/raw/indian movies.csv")

print(deliveries.head())
print(matches.head())
print(movies.head()) 

print("\n========== DATASET INFORMATION ==========")

print("\nDELIVERIES:")
print(deliveries.info())

print("\nMATCHES:")
print(matches.info())

print("\nMOVIES:")
print(movies.info())


print("\n========== MISSING VALUES ANALYSIS ==========")

datasets = {
    "Deliveries": deliveries,
    "Matches": matches,
    "Movies": movies
}

for name, df in datasets.items():
    print(f"\n{name} Dataset")
    print(df.isnull().sum())
    

print("\n========== MATCHES: MISSING VALUE RECORDS ==========")

print("\nMatches with missing city:")
print(matches[matches["city"].isnull()])

print("\nMatches with missing winner:")
print(matches[matches["winner"].isnull()])

print("\nMatches with missing player of the match:")
print(matches[matches["player_of_match"].isnull()])


print("\n========== MOVIES: PLACEHOLDER CHECK ==========")

columns_to_check = ["Year", "Timing(min)", "Rating(10)", "Votes", "Genre"]

for column in columns_to_check:
    print(f"\n{column}")
    print(movies[column].value_counts().head(10))


print("\n========== IPL MATCH INVESTIGATION ==========")

# Inspect the three matches without a winner
missing_winner_matches = matches[matches["winner"].isnull()]

print(
    missing_winner_matches[
        ["id", "date", "city", "team1", "team2",
         "result", "win_by_runs", "win_by_wickets"]
    ].to_string(index=False)
)


print("\n========== MOVIES YEAR INVESTIGATION ==========")

# Check all different Year values, including missing values
print("\nYear value counts:")
print(movies["Year"].value_counts(dropna=False).tail(20))

# Display records where Year is missing
print("\nMovies with missing Year:")
print(movies[movies["Year"].isnull()].head(10).to_string(index=False))


print("\n========== YEAR DATA QUALITY CHECK ==========")

# Convert Year column temporarily to string
year_data = movies["Year"].astype("string").str.strip()

# Identify values containing a four-digit year
valid_years = year_data.str.contains(
    r"\d{4}",
    na=False
)

print("Total movie records:", len(movies))

print("Records containing a four-digit year:", valid_years.sum())

print("Records without a four-digit year:", (~valid_years).sum())

print("\nExamples without a four-digit year:")
print(year_data[~valid_years].value_counts().head(20))


# Check duplicate movie IDs
print("\n========== MOVIE ID CHECK ==========")

print("Missing or invalid movie IDs:")
print((movies["ID"].astype(str).str.strip() == "-").sum())

print("Duplicate movie IDs:")
print(movies["ID"].duplicated().sum())


print("\n========== DUPLICATE ID INVESTIGATION ==========")

# Remove placeholder IDs for this investigation
valid_id_movies = movies[
    movies["ID"].astype(str).str.strip() != "-"
]

# Count duplicate ID occurrences
print(
    "Duplicate ID occurrences:",
    valid_id_movies["ID"].duplicated().sum()
)

# Find all records with repeated IDs
duplicate_records = valid_id_movies[
    valid_id_movies["ID"].duplicated(keep=False)
]

print("\nFirst 20 duplicate ID records:")

print(
    duplicate_records[
        ["ID", "Movie Name", "Year", "Language"]
    ].sort_values("ID").head(20).to_string(index=False)
)

# Count how many unique IDs are duplicated
print(
    "\nUnique IDs appearing more than once:",
    duplicate_records["ID"].nunique()
)


print("\n========== COMPLETE DUPLICATE ROW CHECK ==========")

print(
    "Completely duplicated rows:",
    movies.duplicated().sum()
)


print("\n========== DUPLICATE ID DETAILS ==========")

valid_movies = movies[
    movies["ID"].astype(str).str.strip() != "-"
].copy()

duplicate_ids = valid_movies[
    valid_movies["ID"].duplicated(keep=False)
]

# Check how many different values exist for each repeated ID
duplicate_summary = (
    duplicate_ids.groupby("ID")
    .agg(
        movie_names=("Movie Name", "nunique"),
        years=("Year", "nunique"),
        ratings=("Rating(10)", "nunique"),
        votes=("Votes", "nunique"),
        genres=("Genre", "nunique"),
        languages=("Language", "nunique")
    )
)

print("\nDuplicate ID summary:")
print(duplicate_summary.head(15))

print("\nIDs having different movie names:")
print(
    duplicate_summary[
        duplicate_summary["movie_names"] > 1
    ].shape[0]
)

print("\nIDs having different languages:")
print(
    duplicate_summary[
        duplicate_summary["languages"] > 1
    ].shape[0]
)

print("\n========== MOVIE PLACEHOLDER ANALYSIS ==========")

placeholder_columns = [
    "ID",
    "Timing(min)",
    "Rating(10)",
    "Votes",
    "Genre"
]

for column in placeholder_columns:
    count = (
        movies[column].astype(str).str.strip() == "-"
    ).sum()

    print(f"{column}: {count}")

# Check how many records have '-' in all five columns
all_placeholders = (
    movies[placeholder_columns]
    .astype(str)
    .apply(lambda col: col.str.strip() == "-")
    .all(axis=1)
)

print(
    "\nRecords with '-' in all five columns:",
    all_placeholders.sum()
)
