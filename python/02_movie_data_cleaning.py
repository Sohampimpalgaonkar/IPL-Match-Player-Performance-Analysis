
import re
import pandas as pd
from pathlib import Path

# Get project directory
project_folder = Path(__file__).resolve().parent.parent

# Define file paths
raw_file = project_folder / "data" / "raw" / "indian movies.csv"

# Load original dataset
movies = pd.read_csv(raw_file)

print("Original dataset shape:", movies.shape)

# Replace '-' with proper missing values
movies.replace("-", pd.NA, inplace=True)

print("\nMissing values after replacement:")
print(movies.isnull().sum())


import re

# Extract the first four-digit year
def extract_year(value):
    if pd.isna(value):
        return pd.NA

    match = re.search(r"\d{4}", str(value))

    if match:
        return int(match.group())

    return pd.NA


movies["Year"] = movies["Year"].apply(extract_year)

# Convert Year into nullable integer datatype
movies["Year"] = movies["Year"].astype("Int64")

print("\n========== YEAR CLEANING ==========")

print("Year datatype:", movies["Year"].dtype)

print("Missing years after cleaning:", movies["Year"].isnull().sum())

print("\nFirst 15 cleaned years:")
print(movies["Year"].head(15))


# Remove 'min' from Timing column
movies["Timing(min)"] = (
    movies["Timing(min)"]
    .str.replace(" min", "", regex=False)
)

# Convert Timing into numeric datatype
movies["Timing(min)"] = pd.to_numeric(
    movies["Timing(min)"],
    errors="coerce"
)

print("\n========== TIMING CLEANING ==========")

print("Timing datatype:", movies["Timing(min)"].dtype)

print("Missing timings:", movies["Timing(min)"].isnull().sum())

print("\nFirst 15 cleaned timings:")
print(movies["Timing(min)"].head(15))


# Convert Rating column into numeric
movies["Rating(10)"] = pd.to_numeric(
    movies["Rating(10)"],
    errors="coerce"
)

print("\n========== RATING CLEANING ==========")

print("Rating datatype:", movies["Rating(10)"].dtype)

print("Missing ratings:", movies["Rating(10)"].isnull().sum())

print("\nFirst 15 cleaned ratings:")
print(movies["Rating(10)"].head(15))


# Remove commas from Votes column
movies["Votes"] = movies["Votes"].str.replace(
    ",", "", regex=False
)

# Convert Votes into numeric datatype
movies["Votes"] = pd.to_numeric(
    movies["Votes"],
    errors="coerce"
)

print("\n========== VOTES CLEANING ==========")

print("Votes datatype:", movies["Votes"].dtype)

print("Missing votes:", movies["Votes"].isnull().sum())

print("\nFirst 15 cleaned votes:")
print(movies["Votes"].head(15))


# Clean ID column
movies["ID"] = movies["ID"].str.strip()

print("\n========== ID CLEANING ==========")

print("ID datatype:", movies["ID"].dtype)
print("Missing IDs:", movies["ID"].isnull().sum())

print("\nFirst 15 IDs:")
print(movies["ID"].head(15))


# Clean Genre column
movies["Genre"] = movies["Genre"].str.strip()

print("\n========== GENRE CLEANING ==========")

print("Genre datatype:", movies["Genre"].dtype)
print("Missing genres:", movies["Genre"].isnull().sum())

print("\nFirst 15 genres:")
print(movies["Genre"].head(15))

print("\nTop 20 genre values:")
print(movies["Genre"].value_counts().head(20))


# Clean Language column
movies["Language"] = movies["Language"].str.strip()

print("\n========== LANGUAGE CLEANING ==========")

print("Language datatype:", movies["Language"].dtype)
print("Missing languages:", movies["Language"].isnull().sum())

print("\nFirst 15 languages:")
print(movies["Language"].head(15))

print("\nTop 20 languages:")
print(movies["Language"].value_counts().head(20))


print("\n========== FINAL DATA VALIDATION ==========")

print("\nFinal dataset shape:")
print(movies.shape)

print("\nFinal column datatypes:")
print(movies.dtypes)

print("\nMissing values in each column:")
print(movies.isnull().sum())

print("\nFirst 10 rows of cleaned dataset:")
print(movies.head(10))

print("\nDuplicate complete rows:")
print(movies.duplicated().sum())


# Inspect duplicate rows
print("\n========== DUPLICATE ROW INSPECTION ==========")

duplicate_rows = movies[movies.duplicated(keep=False)]

print("Total rows involved in duplicates:", len(duplicate_rows))

print("\nDuplicate records:")
print(duplicate_rows.sort_values(by="Movie Name").to_string(index=False))


# Remove exact duplicate rows
movies.drop_duplicates(inplace=True)

print("\n========== DUPLICATE REMOVAL ==========")

print("Dataset shape after removing duplicates:", movies.shape)

print("Remaining duplicate rows:", movies.duplicated().sum())



# Save cleaned dataset

cleaned_folder = project_folder / "data" / "cleaned"

cleaned_folder.mkdir(parents=True, exist_ok=True)

cleaned_file = cleaned_folder / "indian_movies_cleaned.csv"

movies.to_csv(cleaned_file, index=False)

print("\n========== FILE SAVED SUCCESSFULLY ==========")
print("Saved file:", cleaned_file)
print("Final dataset shape:", movies.shape)
