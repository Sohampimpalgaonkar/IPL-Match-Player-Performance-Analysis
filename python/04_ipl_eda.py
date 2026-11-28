
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path 
import squarify 

# Get project directory
project_folder = Path(__file__).resolve().parent.parent

# Define cleaned data folder
data_folder = project_folder / "data" / "cleaned"

# Load cleaned datasets
matches = pd.read_csv(data_folder / "matches_cleaned.csv")

deliveries = pd.read_csv(data_folder / "deliveries_cleaned.csv")

# Convert date column into datetime
matches["date"] = pd.to_datetime(matches["date"])

print("========== IPL EDA: DATA LOADING ==========")

print("Matches dataset:", matches.shape)
print("Deliveries dataset:", deliveries.shape)

print("\nMatches dataset preview:")
print(matches.head())

print("\nDeliveries dataset preview:")
print(deliveries.head())

team_wins = matches["winner"].value_counts()

print("\n========== TEAM-WISE MATCH WINS ==========")
print(team_wins)


# Team-wise match wins visualization

plt.figure(figsize=(12, 7))

sns.barplot(
    x=team_wins.values,
    y=team_wins.index
)

plt.title("Most Successful IPL Teams (Match Wins)", fontsize=16)
plt.xlabel("Total Matches Won", fontsize=12)
plt.ylabel("IPL Teams", fontsize=12)
for index, value in enumerate(team_wins.values):
    plt.text(value + 0.5, index, str(value), va="center")

plt.tight_layout()
plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_team_wins.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Top 10 batsmen by total runs

batsman_runs = (
    deliveries.groupby("batsman")["batsman_runs"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== TOP 10 BATSMEN ==========")
print(batsman_runs.head(10))

# Top 10 batsmen visualization

top_10_batsmen = batsman_runs.head(10)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_10_batsmen.values,
    y=top_10_batsmen.index
)

plt.title("Top 10 Batsmen by Total IPL Runs", fontsize=16)
plt.xlabel("Total Runs", fontsize=12)
plt.ylabel("Batsmen", fontsize=12)

for index, value in enumerate(top_10_batsmen.values):
    plt.text(value + 10, index, str(value), va="center")

plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_top_10_batsmen.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Inspect different types of dismissals

print("\n========== DISMISSAL TYPES ==========")

print(deliveries["dismissal_kind"].value_counts())

# Dismissal types credited to bowlers

bowler_wicket_types = [
    "caught",
    "bowled",
    "lbw",
    "stumped",
    "caught and bowled",
    "hit wicket"
]

# Filter only bowler-credited wickets
wickets = deliveries[
    deliveries["dismissal_kind"].isin(bowler_wicket_types)
]

# Calculate wickets by each bowler
bowler_wickets = (
    wickets.groupby("bowler")["dismissal_kind"]
    .count()
    .sort_values(ascending=False)
)

print("\n========== TOP 10 BOWLERS ==========")
print(bowler_wickets.head(10))


# Top 10 bowlers visualization

top_10_bowlers = bowler_wickets.head(10)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_10_bowlers.values,
    y=top_10_bowlers.index
)

plt.title("Top 10 IPL Bowlers by Wickets", fontsize=16)
plt.xlabel("Total Wickets", fontsize=12)
plt.ylabel("Bowlers", fontsize=12)

for index, value in enumerate(top_10_bowlers.values):
    plt.text(value + 0.5, index, str(value), va="center")

plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_top_10_bowlers.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# IPL seasons available in the dataset

print("\n========== IPL SEASONS ==========")

print(sorted(matches["season"].unique()))

# Season-wise team wins

season_team_wins = (
    matches.groupby(["season", "winner"])
    .size()
    .reset_index(name="total_wins")
)

print("\n========== SEASON-WISE TEAM WINS ==========")
print(season_team_wins.head(20))

# Find the team with the most wins in each season

season_top_teams = (
    season_team_wins
    .loc[season_team_wins.groupby("season")["total_wins"].idxmax()]
    .reset_index(drop=True)
)

print("\n========== TOP TEAM IN EACH SEASON ==========")
print(season_top_teams)



# Top team in each IPL season visualization

plt.figure(figsize=(14, 7))

sns.barplot(
    data=season_top_teams,
    x="season",
    y="total_wins",
    hue="winner",
    dodge=False,
    palette="Set2"
)

plt.title("Most Winning IPL Team in Each Season", fontsize=16)
plt.xlabel("IPL Season", fontsize=12)
plt.ylabel("Total Matches Won", fontsize=12)

plt.legend(
    title="IPL Teams",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_top_team_each_season.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show() 


team_runs = (
    deliveries.groupby("batting_team")["total_runs"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== TOP 10 TEAMS BY TOTAL RUNS ==========")
print(team_runs.head(10))




# Top 10 IPL Teams by Total Runs - Column Chart

top_10_teams_runs = team_runs.head(10)

plt.figure(figsize=(13, 7))

sns.barplot(
    x=top_10_teams_runs.index,
    y=top_10_teams_runs.values,
    hue=top_10_teams_runs.index,
    palette="viridis",
    legend=False
)

plt.title("Top 10 IPL Teams by Total Runs", fontsize=16)
plt.xlabel("IPL Teams", fontsize=12)
plt.ylabel("Total Runs", fontsize=12)

plt.xticks(rotation=45, ha="right")

for index, value in enumerate(top_10_teams_runs.values):
    plt.text(index, value + 200, str(value), ha="center")

plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_top_10_teams_runs.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Season-wise performance of top 5 IPL teams

top_5_teams = [
    "Mumbai Indians",
    "Chennai Super Kings",
    "Royal Challengers Bangalore",
    "Kolkata Knight Riders",
    "Rajasthan Royals"
]

season_team_performance = (
    matches[matches["winner"].isin(top_5_teams)]
    .groupby(["season", "winner"])
    .size()
    .reset_index(name="total_wins")
)

print("\n========== TOP 5 TEAMS: SEASON-WISE PERFORMANCE ==========")
print(season_team_performance)


# Prepare complete season-wise data for line chart

season_wins_pivot = season_team_performance.pivot(
    index="season",
    columns="winner",
    values="total_wins"
).fillna(0)

print("\n========== SEASON-WISE WINS PIVOT TABLE ==========")
print(season_wins_pivot)


# Line chart: Season-wise performance of top 5 IPL teams

plt.figure(figsize=(14, 7))

for team in season_wins_pivot.columns:
    plt.plot(
        season_wins_pivot.index,
        season_wins_pivot[team],
        marker="o",
        linewidth=2,
        label=team
    )

plt.title("Season-wise Performance of Top 5 IPL Teams (2008–2017)", fontsize=16)
plt.xlabel("IPL Season", fontsize=12)
plt.ylabel("Total Matches Won", fontsize=12)

plt.xticks(season_wins_pivot.index)
plt.yticks(range(0, 15, 2))

plt.grid(axis="both", linestyle="--", alpha=0.5)

plt.legend(
    title="IPL Teams",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_season_wise_team_performance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()




# Toss impact on match results

toss_match_wins = matches[
    matches["winner"].notna()
].copy()

toss_match_wins["toss_winner_won_match"] = (
    toss_match_wins["toss_winner"] == toss_match_wins["winner"]
)

toss_impact = toss_match_wins[
    "toss_winner_won_match"
].value_counts()

print("\n========== TOSS IMPACT ANALYSIS ==========")

print("Total matches with a winner:", len(toss_match_wins))

print("Toss winner also won the match:",
      toss_impact.get(True, 0))

print("Toss winner lost the match:",
      toss_impact.get(False, 0))

toss_win_percentage = (
    toss_impact.get(True, 0) / len(toss_match_wins)
) * 100

print("Toss-to-match win percentage:",
      round(toss_win_percentage, 2), "%")


# Donut chart: Toss winner vs match winner

labels = ["Toss Winner Won Match", "Toss Winner Lost Match"]

values = [
    toss_impact.get(True, 0),
    toss_impact.get(False, 0)
]

plt.figure(figsize=(8, 8))

plt.pie(
    values,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.80,
    wedgeprops={"width": 0.40, "edgecolor": "white"}
)

plt.title("Impact of Toss on IPL Match Results (2008–2017)", fontsize=15)

plt.text(
    0, 0,
    f"{sum(values)}\nMatches",
    ha="center",
    va="center",
    fontsize=15,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_toss_impact_donut.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()



# Toss decision analysis

toss_decision_analysis = (
    matches[matches["winner"].notna()]
    .groupby("toss_decision")
    .agg(
        total_matches=("id", "count"),
        toss_winner_match_wins=(
            "toss_winner",
            lambda x: (
                x == matches.loc[x.index, "winner"]
            ).sum()
        )
    )
)

toss_decision_analysis["win_percentage"] = (
    toss_decision_analysis["toss_winner_match_wins"]
    / toss_decision_analysis["total_matches"]
) * 100

print("\n========== TOSS DECISION ANALYSIS ==========")
print(toss_decision_analysis.round(2))



# Lollipop chart: Toss decision vs match win percentage

plt.figure(figsize=(9, 6))

decisions = toss_decision_analysis.index
win_rates = toss_decision_analysis["win_percentage"]

plt.hlines(
    y=decisions,
    xmin=0,
    xmax=win_rates,
    linewidth=3,
    color="skyblue"
)

plt.scatter(
    win_rates,
    decisions,
    s=180,
    color="darkblue",
    zorder=3
)

for decision, rate in zip(decisions, win_rates):
    plt.text(
        rate + 1,
        decision,
        f"{rate:.2f}%",
        va="center",
        fontsize=12
    )

plt.title("Toss Decision vs Match Win Percentage", fontsize=16)
plt.xlabel("Toss Winner's Match Win Percentage (%)")
plt.ylabel("Toss Decision")

plt.xlim(0, 70)
plt.grid(axis="x", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_toss_decision_lollipop.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()



# Venue-wise IPL match analysis

venue_matches = (
    matches["venue"]
    .value_counts()
)

print("\n========== VENUE-WISE MATCH ANALYSIS ==========")

print("Total number of venues:", matches["venue"].nunique())

print("\nTop 10 venues by matches hosted:")
print(venue_matches.head(10))

print("\nVenue with the highest number of matches:")
print(venue_matches.idxmax(), "-", venue_matches.max(), "matches") 


# Treemap: Top 10 IPL venues by matches hosted

top_10_venues = venue_matches.head(10)

plt.figure(figsize=(14, 8))

labels = [
    f"{venue}\n{count} matches"
    for venue, count in top_10_venues.items()
]

squarify.plot(
    sizes=top_10_venues.values,
    label=labels,
    alpha=0.85,
    text_kwargs={"fontsize": 9}
)

plt.title("Top 10 IPL Venues by Matches Hosted", fontsize=16)
plt.axis("off")

plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_top_10_venues_treemap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()



# EDA 10: Batting First vs Chasing Success

print("\n========== BATTING FIRST VS CHASING ANALYSIS ==========")

print("\nWin by runs:")
print(matches["win_by_runs"].value_counts().head(10))

print("\nWin by wickets:")
print(matches["win_by_wickets"].value_counts().head(10))

print("\nTotal matches with a winner:")
print(matches["winner"].notna().sum())


# Keep only matches with a recorded winner
completed_matches = matches[matches["winner"].notna()].copy()

# Classify the winning method
completed_matches["win_type"] = "Other"

completed_matches.loc[
    completed_matches["win_by_runs"] > 0,
    "win_type"
] = "Batting First"

completed_matches.loc[
    completed_matches["win_by_wickets"] > 0,
    "win_type"
] = "Chasing"

# Count victories by winning method
win_type_counts = completed_matches["win_type"].value_counts()

print("\n========== WINNING METHOD SUMMARY ==========")
print(win_type_counts)

print("\nTotal classified matches:")
print(completed_matches["win_type"].value_counts().sum())


# Calculate winning method percentages

win_type_percentage = (
    completed_matches["win_type"]
    .value_counts(normalize=True) * 100
)

print("\n========== WINNING METHOD PERCENTAGES ==========")
print(win_type_percentage.round(2))



# 100% Stacked Bar Chart: Batting First vs Chasing

chart_data = win_type_percentage.reindex(
    ["Batting First", "Chasing", "Other"]
)

plt.figure(figsize=(12, 4))

left_position = 0

for method, percentage in chart_data.items():

    plt.barh(
        "Winning Method",
        percentage,
        left=left_position,
        label=f"{method} ({percentage:.2f}%)"
    )

    plt.text(
        left_position + percentage / 2,
        0,
        f"{percentage:.1f}%",
        ha="center",
        va="center",
        fontsize=11
    )

    left_position += percentage

plt.title(
    "IPL Winning Methods: Batting First vs Chasing (2008–2017)",
    fontsize=15
)

plt.xlabel("Percentage of Matches Won (%)")
plt.xlim(0, 100)
plt.yticks([])
plt.legend(
    title="Winning Method",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_batting_first_vs_chasing.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# EDA 11: Player of the Match Analysis

player_awards = (
    matches["player_of_match"]
    .value_counts()
)

print("\n========== PLAYER OF THE MATCH ANALYSIS ==========")

print("\nTotal unique award winners:")
print(matches["player_of_match"].nunique())

print("\nTop 10 players with most awards:")
print(player_awards.head(10))


# Top 10 Player of the Match award winners

top_10_players = player_awards.head(10)

total_awards = player_awards.sum()

top_10_percentage = (
    top_10_players / total_awards
) * 100

print("\n========== TOP 10 PLAYER AWARD SHARE ==========")

print(
    pd.DataFrame({
        "Awards": top_10_players,
        "Percentage": top_10_percentage.round(2)
    })
)

print("\nTotal recorded awards:", total_awards)



# Horizontal Dot Plot: Top 10 Player of the Match Winners

plt.figure(figsize=(12, 7))

plt.hlines(
    y=top_10_players.index,
    xmin=0,
    xmax=top_10_players.values,
    alpha=0.5,
    linewidth=2
)

plt.scatter(
    top_10_players.values,
    top_10_players.index,
    s=120
)

# Add award counts beside each dot
for player, awards in top_10_players.items():
    plt.text(
        awards + 0.3,
        player,
        str(awards),
        va="center",
        fontsize=10
    )

plt.title(
    "Top 10 IPL Players by Player of the Match Awards (2008–2017)",
    fontsize=15
)

plt.xlabel("Number of Player of the Match Awards")
plt.ylabel("Players")

plt.xlim(0, 21)
plt.grid(axis="x", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_top_10_player_awards.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# EDA 12: Season-wise Scoring Trends

match_scores = (
    deliveries.groupby("match_id")["total_runs"]
    .sum()
    .reset_index(name="total_runs")
)

print("\n========== MATCH-WISE TOTAL RUNS ==========")
print(match_scores.head(10))

print("\nTotal matches in deliveries dataset:")
print(match_scores["match_id"].nunique())


# Merge match scores with season information

season_scores = match_scores.merge(
    matches[["id", "season"]],
    left_on="match_id",
    right_on="id",
    how="left"
)

print("\n========== MATCH SCORES WITH SEASONS ==========")
print(season_scores.head(10))

print("\nMissing season values:")
print(season_scores["season"].isna().sum())

print("\nTotal records after merging:")
print(season_scores.shape[0])


# Season-wise scoring analysis

season_scoring = (
    season_scores.groupby("season")
    .agg(
        total_runs=("total_runs", "sum"),
        total_matches=("match_id", "count"),
        average_runs=("total_runs", "mean")
    )
    .reset_index()
)

season_scoring["average_runs"] = (
    season_scoring["average_runs"].round(2)
)

print("\n========== SEASON-WISE SCORING TRENDS ==========")
print(season_scoring)



# Area Chart: Season-wise Average Runs

plt.figure(figsize=(13, 7))

plt.fill_between(
    season_scoring["season"],
    season_scoring["average_runs"],
    alpha=0.3
)

plt.plot(
    season_scoring["season"],
    season_scoring["average_runs"],
    marker="o",
    linewidth=2.5
)

# Display values
for season, runs in zip(
    season_scoring["season"],
    season_scoring["average_runs"]
):
    plt.text(
        season,
        runs + 1.5,
        str(runs),
        ha="center",
        fontsize=9
    )

plt.title(
    "Season-wise Average IPL Match Runs (2008–2017)",
    fontsize=16
)

plt.xlabel("IPL Season", fontsize=12)
plt.ylabel("Average Runs per Match", fontsize=12)

plt.xticks(season_scoring["season"])
plt.ylim(270, 330)

plt.grid(axis="both", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.savefig(
    project_folder / "reports" / "ipl_season_wise_scoring_trends.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

