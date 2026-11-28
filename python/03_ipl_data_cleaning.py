
import pandas as pd
from pathlib import Path

# Get project directory
project_folder = Path(__file__).resolve().parent.parent

# Define raw data folder
data_folder = project_folder / "data" / "raw"

# Load IPL datasets
matches = pd.read_csv(data_folder / "matches.csv")
deliveries = pd.read_csv(data_folder / "deliveries.csv")

# Display dataset information
print("========== IPL DATASET INSPECTION ==========")

print("\nMATCHES DATASET")
print("Shape:", matches.shape)
print("\nColumns:")
print(matches.columns.tolist())

print("\nDELIVERIES DATASET")
print("Shape:", deliveries.shape)
print("\nColumns:")
print(deliveries.columns.tolist())

print("\nMatches missing values:")
print(matches.isnull().sum())

print("\nDeliveries missing values:")
print(deliveries.isnull().sum())


# Investigate missing city values
print("\n========== MISSING CITY INVESTIGATION ==========")

missing_city = matches[matches["city"].isnull()]

print(missing_city[["id", "season", "date", "city", "venue"]].to_string(index=False))


# Investigate missing winner values
print("\n========== MISSING WINNER INVESTIGATION ==========")

missing_winner = matches[matches["winner"].isnull()]

print(missing_winner[
    ["id", "season", "team1", "team2", "result",
     "win_by_runs", "win_by_wickets", "winner", "player_of_match"]
].to_string(index=False))


# Fill missing city values
matches["city"] = matches["city"].fillna("Dubai")


# Remove umpire3 column because all values are missing
matches.drop(columns=["umpire3"], inplace=True)


# Convert date column into datetime format
matches["date"] = pd.to_datetime(matches["date"])


# Display cleaning results
print("\n========== MATCHES DATA CLEANING ==========")

print("Dataset shape after cleaning:", matches.shape)

print("\nMissing values after cleaning:")
print(matches.isnull().sum())

print("\nDate datatype:", matches["date"].dtype)

print("\nUpdated city values:")
print(matches["city"].value_counts().head(10))



print("\n========== DELIVERIES DATA TYPE INSPECTION ==========")

print(deliveries.dtypes)

print("\n========== DELIVERIES FIRST 10 ROWS ==========")

print(deliveries.head(10).to_string(index=False))


print("\n========== DELIVERIES DATA TYPES ==========")
print(deliveries.dtypes)


# Check duplicate records in deliveries dataset

print("\n========== DELIVERIES DUPLICATE INSPECTION ==========")

print("Total duplicate rows:", deliveries.duplicated().sum())

duplicate_deliveries = deliveries[deliveries.duplicated(keep=False)]

print("Total rows involved in duplicates:", len(duplicate_deliveries))

print("\nDuplicate records:")
print(duplicate_deliveries.head(20).to_string(index=False))


# Remove exact duplicate deliveries
deliveries.drop_duplicates(inplace=True)

print("\n========== DUPLICATE REMOVAL ==========")

print("Dataset shape after removing duplicates:", deliveries.shape)

print("Remaining duplicate rows:", deliveries.duplicated().sum())


# Final validation of Matches dataset
print("\n========== FINAL MATCHES VALIDATION ==========")

print("Final shape:", matches.shape)
print("Total duplicate rows:", matches.duplicated().sum())

print("\nMissing values:")
print(matches.isnull().sum())


# Final validation of Deliveries dataset
print("\n========== FINAL DELIVERIES VALIDATION ==========")

print("Final shape:", deliveries.shape)
print("Total duplicate rows:", deliveries.duplicated().sum())

print("\nMissing values:")
print(deliveries.isnull().sum())


# Create cleaned data folder
cleaned_folder = project_folder / "data" / "cleaned"
cleaned_folder.mkdir(parents=True, exist_ok=True)

# Save cleaned matches dataset
matches_file = cleaned_folder / "matches_cleaned.csv"
matches.to_csv(matches_file, index=False)

# Save cleaned deliveries dataset
deliveries_file = cleaned_folder / "deliveries_cleaned.csv"
deliveries.to_csv(deliveries_file, index=False)

# Display save confirmation
print("\n========== IPL FILES SAVED SUCCESSFULLY ==========")

print("Matches file:", matches_file)
print("Matches shape:", matches.shape)

print("\nDeliveries file:", deliveries_file)
print("Deliveries shape:", deliveries.shape)

