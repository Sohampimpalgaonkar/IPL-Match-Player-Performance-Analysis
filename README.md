# IPL Match & Player Performance Analysis

## 1. Project Overview

The IPL Match & Player Performance Analysis project
focuses on analyzing Indian Premier League (IPL) data
from 2008 to 2017.

The main objective of this project is to explore team
performance, player statistics, match outcomes, toss
decisions, and season-wise trends using data analytics
tools.

The project uses Python, MySQL, Microsoft Excel, and
Power BI to clean, analyze, visualize, and present
meaningful insights from the IPL dataset. 

## 2. Project Objectives

The key objectives of this project are:

- Analyze IPL team performance across different seasons.
- Identify the top-performing batsmen and bowlers.
- Compare team wins and overall match performance.
- Analyze the relationship between toss decisions and match results.
- Compare batting-first and chasing performance.
- Identify the most successful teams across IPL seasons.
- Analyze venue-wise match statistics.
- Create interactive dashboards to present meaningful insights.
- Practice real-world data analysis using Python, SQL, Excel, and Power BI.

## 3. Dataset Description

This project uses two datasets:

### 1. Matches Dataset
Contains match-level information about IPL matches.

Important columns include:
- id
- season
- date
- team1
- team2
- toss_winner
- toss_decision
- winner
- player_of_match
- venue
- city

### 2. Deliveries Dataset
Contains ball-by-ball information for IPL matches.

Important columns include:
- match_id
- inning
- batting_team
- bowling_team
- batsman
- bowler
- batsman_runs
- total_runs
- dismissal_kind
- over

### Dataset Summary

| Dataset | Records |
|---|---:|
| Matches | 636 |
| Deliveries | 150,459 |

The datasets cover IPL seasons from 2008 to 2017.

## 4. Tools and Technologies Used

The following tools and technologies were used
throughout this project:

| Tool | Purpose |
|---|---|
| Python | Data cleaning, exploratory data analysis, and visualization |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| MySQL | Database management and SQL analysis |
| Microsoft Excel | Data analysis, PivotTables, charts, and dashboard creation |
| Power BI | Interactive dashboard development |
| VS Code | Python development and project management |
| GitHub | Project version control and portfolio presentation | 

## 5. Data Cleaning and Preprocessing

Data cleaning was performed using Python and Pandas
to improve data quality and ensure accurate analysis.

### Matches Dataset
- Removed the unnecessary `umpire3` column.
- Filled missing city values with Dubai for 7 records.
- Handled missing winner values for 3 no-result matches.
- Converted date columns into appropriate date format.
- Checked missing values and duplicate records.

### Deliveries Dataset
- Removed 1 exact duplicate record.
- Checked missing values and data consistency.
- Verified the relationship between match IDs and delivery records.

### Final Cleaned Dataset

| Dataset | Original Records | Cleaned Records |
|---|---:|---:|
| Matches | 636 | 636 |
| Deliveries | 150,460 | 150,459 |

## 6. Python – Exploratory Data Analysis (EDA)

Python was used to perform Exploratory Data Analysis (EDA),
identify patterns, and generate visual insights from the
cleaned IPL datasets.

### Libraries Used
- Pandas
- NumPy
- Matplotlib
- Squarify

### Analysis Performed

1. Team-wise match wins.
2. Top 10 batsmen by total runs.
3. Top 10 bowlers by wickets.
4. Season-wise top-performing teams.
5. Team-wise total runs.
6. Season-wise team performance.
7. Toss winner vs match winner analysis.
8. Toss decision analysis.
9. Top venues by number of matches.
10. Batting first vs chasing analysis.
11. Player of the Match analysis.
12. Season-wise average match runs.

### Key Findings

- Mumbai Indians recorded the highest number of match wins (92).
- Suresh Raina scored the highest total runs (4,548).
- Lasith Malinga recorded the highest number of credited wickets (154).
- Chinnaswamy Stadium hosted the highest number of matches (66).
- The toss winner also won 325 out of 633 matches with a result (51.34%).
- Teams choosing to field after winning the toss had a higher win percentage (55.37%) than teams choosing to bat (45.42%).


## 7. SQL Analysis

MySQL was used to perform structured queries and analyze
IPL match-level and ball-by-ball data.

### SQL Concepts Used

- SELECT, WHERE and ORDER BY
- GROUP BY and HAVING
- Aggregate functions (COUNT, SUM, AVG)
- INNER JOIN
- Common Table Expressions (CTEs)
- Window Functions
- ROW_NUMBER(), RANK() and DENSE_RANK()
- Data validation and duplicate checking

### Analysis Performed

1. Team-wise match wins.
2. Top 10 batsmen by total runs.
3. Top 10 bowlers by wickets.
4. Team-wise total runs.
5. Toss decision and match outcome analysis.
6. Season-wise team performance.
7. Venue-wise match analysis.
8. Highest individual scores.
9. Best bowling performances.
10. Powerplay, middle-over and death-over analysis.
11. Extras analysis.
12. Data validation and consistency checks.

### Key Findings

- Mumbai Indians recorded 92 match wins.
- Suresh Raina topped the batting analysis with 4,548 runs.
- Lasith Malinga topped the bowling analysis with 154 credited wickets.
- The death overs had the highest scoring rate at 9.42 runs per over.
- Chinnaswamy Stadium hosted 66 matches.


## 8. Microsoft Excel Analysis and Dashboard

Microsoft Excel was used to perform data analysis,
create PivotTables, generate charts, and build an
interactive dashboard.

### Excel Features Used

- Excel Tables
- PivotTables
- PivotCharts
- IF, AND and SUMIF functions
- Data sorting and filtering
- Slicers
- Dashboard formatting

### Analysis and Visualizations

1. Team-wise match wins.
2. Top 10 batsmen by runs.
3. Top 10 bowlers by wickets.
4. Season-wise average match runs.
5. Toss decision vs match success.

### Dashboard Features

- KPI cards displaying key project metrics.
- Interactive Season slicer.
- Interactive Winner slicer.
- PivotCharts connected to slicers.
- Organized dashboard layout for easier analysis.


## 9. Power BI Dashboard

Power BI was used to create an interactive IPL analytics
dashboard to present team performance, player statistics,
and match-related insights.

### Power BI Features Used

- Data import using CSV files.
- Data modelling and table relationships.
- One-to-many relationships.
- DAX calculated columns and measures.
- Interactive charts and KPI cards.
- Season and Winner slicers.
- Visual formatting and dashboard customization.

### Dashboard Visualizations

1. Team-wise match wins.
2. Top 10 batsmen by runs.
3. Top 10 bowlers by wickets.
4. Season-wise average match runs.
5. Toss decision vs match success.

### KPI Cards

- Total Matches: 636
- Total Deliveries: 150,459
- Most Successful Team: Mumbai Indians
- Top Run Scorer: SK Raina

### Interactive Features

- Season slicer to filter the analysis by IPL season.
- Winner slicer to filter matches by winning team.
- Dynamic charts and KPI cards that respond to slicer selections.
- Customized cricket stadium-themed dashboard design.


## 10. Overall Project Insights

The analysis of IPL data from 2008 to 2017 revealed
several interesting patterns:

- Mumbai Indians emerged as the most successful team
  with 92 match wins.
- Suresh Raina was the leading run scorer with 4,548 runs.
- Lasith Malinga led the bowling analysis with 154
  credited wickets.
- Teams choosing to field after winning the toss had
  a higher win percentage than teams choosing to bat.
- Death overs recorded the highest scoring rate.
- Chinnaswamy Stadium hosted the most matches.

## 11. Conclusion

This project provided practical experience in the
end-to-end data analytics process, from data cleaning
and exploration to SQL analysis and dashboard creation.

By using Python, MySQL, Microsoft Excel, and Power BI,
the project transformed raw IPL data into meaningful
insights and interactive visualizations.

The project strengthened practical skills in data
preprocessing, analytical thinking, SQL querying,
data visualization, and dashboard development.


## 12. Project Folder Structure

JioHotstar_Analytics_Project/
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── python/
│   ├── dataset_inspection.py
│   ├── movie_data_cleaning.py
│   ├── ipl_data_cleaning.py
│   └── ipl_eda.py
│
├── sql/
│   └── ipl_analysis.sql
│
├── excel/
│   └── IPL_Excel_Analysis.xlsx
│
├── power bi/
│   └── IPL_Analytics_Dashboard.pbix
│
├── reports/
│   └── charts/
│
└── README.md 


## 📊 Dashboard Previews

### Excel Dashboard

![Excel Dashboard](dashboard_screenshots/Excel_dashboard.png)

### Power BI Dashboard

![Power BI Dashboard](dashboard_screenshots/PowerBi_Dashboard.png) 

