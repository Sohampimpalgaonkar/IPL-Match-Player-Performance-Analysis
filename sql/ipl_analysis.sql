-- =====================================================
-- IPL CRICKET ANALYTICS PROJECT
-- SQL DATA ANALYSIS
-- Dataset: IPL Matches and Ball-by-Ball Deliveries
-- Seasons: 2008 - 2017
-- Database: ipl_analytics
-- =====================================================

-- This SQL script contains queries for:
-- 1. Database exploration
-- 2. Team performance analysis
-- 3. Player performance analysis
-- 4. Toss and match analysis
-- 5. Season-wise analysis
-- 6. Venue analysis
-- 7. Advanced IPL analysis
-- 8. Data validation

USE ipl_analytics;

-- =====================================================
-- SECTION 1: DATABASE EXPLORATION
-- =====================================================

-- 1. Total number of matches
SELECT COUNT(*) AS total_matches
FROM matches;

-- 2. Total number of deliveries
SELECT COUNT(*) AS total_deliveries
FROM deliveries;

-- 3. Preview matches table
SELECT *
FROM matches
LIMIT 5;

-- 4. Preview deliveries table
SELECT *
FROM deliveries
LIMIT 5; 

-- =====================================================
-- SECTION 2: TEAM PERFORMANCE ANALYSIS
-- =====================================================

-- 1. Top 5 teams by total matches won

SELECT
    winner,
    COUNT(*) AS total_wins
FROM matches
GROUP BY winner
ORDER BY total_wins DESC
LIMIT 5;


-- 2. Top 10 teams by total runs scored

SELECT
    batting_team,
    SUM(total_runs) AS total_runs
FROM deliveries
GROUP BY batting_team
ORDER BY total_runs DESC
LIMIT 10;

-- =====================================================
-- SECTION 3: PLAYER PERFORMANCE ANALYSIS
-- =====================================================

-- 1. Top 10 batsmen by total runs

SELECT
    batsman,
    SUM(batsman_runs) AS total_runs
FROM deliveries
GROUP BY batsman
ORDER BY total_runs DESC
LIMIT 10;


-- 2. Top 10 bowlers by wickets taken

SELECT
    bowler,
    COUNT(CASE
        WHEN dismissal_kind IN (
            'caught',
            'bowled',
            'lbw',
            'stumped',
            'caught and bowled',
            'hit wicket'
        )
        THEN 1
    END) AS total_wickets
FROM deliveries
GROUP BY bowler
ORDER BY total_wickets DESC
LIMIT 10;

-- =====================================================
-- SECTION 4: TOSS AND MATCH ANALYSIS
-- =====================================================

-- 1. Toss winner: Did they also win the match?

SELECT
    CASE
        WHEN toss_winner = winner THEN 'Toss Winner Won'
        ELSE 'Toss Winner Lost'
    END AS toss_result,
    COUNT(*) AS total_matches
FROM matches
GROUP BY toss_result;


-- 2. Toss decision: Bat or Field?

SELECT
    toss_decision,
    COUNT(*) AS total_matches
FROM matches
GROUP BY toss_decision;


-- 3. Match wins based on toss decision

SELECT
    toss_decision,
    COUNT(*) AS total_matches,
    SUM(CASE
        WHEN toss_winner = winner THEN 1
        ELSE 0
    END) AS toss_winner_match_wins
FROM matches
GROUP BY toss_decision;

WITH first_innings AS (
    SELECT
        match_id,
        MAX(
            CASE
                WHEN inning = 1 THEN batting_team
            END
        ) AS batting_first_team
    FROM deliveries
    GROUP BY match_id
)
SELECT
    CASE
        WHEN m.winner = fi.batting_first_team
            THEN 'Batting First'

        WHEN m.winner IN (m.team1, m.team2)
             AND m.winner <> fi.batting_first_team
            THEN 'Chasing'

        ELSE 'Other'
    END AS match_category,

    COUNT(*) AS total_matches

FROM matches m
LEFT JOIN first_innings fi
    ON m.id = fi.match_id
GROUP BY match_category;

-- =====================================================
-- SECTION 5: SEASON-WISE ANALYSIS
-- =====================================================

-- 1. Total matches played in each season

SELECT
    season,
    COUNT(*) AS total_matches
FROM matches
GROUP BY season
ORDER BY season;


-- 2. Top team by wins in each season

WITH season_wins AS (
    SELECT
        season,
        winner,
        COUNT(*) AS total_wins
    FROM matches
    GROUP BY season, winner
),
ranked_teams AS (
    SELECT
        season,
        winner,
        total_wins,
        ROW_NUMBER() OVER (
            PARTITION BY season
            ORDER BY total_wins DESC
        ) AS team_rank
    FROM season_wins
)
SELECT
    season,
    winner,
    total_wins
FROM ranked_teams
WHERE team_rank = 1
ORDER BY season;


-- 3. Average match runs by season

SELECT
    m.season,
    ROUND(AVG(match_runs.total_runs), 2) AS avg_match_runs
FROM matches m
JOIN (
    SELECT
        match_id,
        SUM(total_runs) AS total_runs
    FROM deliveries
    GROUP BY match_id
) AS match_runs
ON m.id = match_runs.match_id
GROUP BY m.season
ORDER BY m.season;

-- =====================================================
-- SECTION 6: VENUE ANALYSIS
-- =====================================================

-- Top 10 venues by number of matches hosted

SELECT
    venue,
    COUNT(*) AS total_matches
FROM matches
GROUP BY venue
ORDER BY total_matches DESC
LIMIT 10;

-- =====================================================
-- SECTION 7: ADVANCED IPL ANALYSIS
-- =====================================================

-- 1. Team Win Percentage by Season

WITH team_matches AS (
    SELECT season, team1 AS team
    FROM matches

    UNION ALL

    SELECT season, team2 AS team
    FROM matches
),
team_wins AS (
    SELECT
        season,
        winner AS team,
        COUNT(*) AS total_wins
    FROM matches
    GROUP BY season, winner
)
SELECT
    tm.season,
    tm.team,
    COUNT(*) AS matches_played,
    COALESCE(tw.total_wins, 0) AS total_wins,
    ROUND(
        COALESCE(tw.total_wins, 0) * 100.0 / COUNT(*), 2
    ) AS win_percentage
FROM team_matches tm
LEFT JOIN team_wins tw
    ON tm.season = tw.season
    AND tm.team = tw.team
GROUP BY tm.season, tm.team, tw.total_wins
ORDER BY tm.season, win_percentage DESC;


-- 2. Highest Individual Batting Scores

SELECT
    m.season,
    d.match_id,
    d.inning,
    d.batsman,
    SUM(d.batsman_runs) AS individual_score
FROM deliveries d
JOIN matches m
    ON d.match_id = m.id
GROUP BY
    m.season, d.match_id, d.inning, d.batsman
ORDER BY individual_score DESC
LIMIT 10;


-- 3. Best Individual Bowling Performances

SELECT
    m.season,
    d.match_id,
    d.bowler,
    COUNT(
        CASE
            WHEN d.dismissal_kind IN (
                'caught',
                'bowled',
                'lbw',
                'stumped',
                'caught and bowled',
                'hit wicket'
            )
            THEN 1
        END
    ) AS wickets,
    SUM(
        d.total_runs
        - d.bye_runs
        - d.legbye_runs
        - d.penalty_runs
    ) AS runs_conceded
FROM deliveries d
JOIN matches m
    ON d.match_id = m.id
GROUP BY m.season, d.match_id, d.bowler
ORDER BY wickets DESC, runs_conceded ASC
LIMIT 10;


-- 4. Powerplay, Middle Overs and Death Overs Analysis

SELECT
    CASE
        WHEN `over` BETWEEN 1 AND 6 THEN 'Powerplay'
        WHEN `over` BETWEEN 7 AND 15 THEN 'Middle Overs'
        ELSE 'Death Overs'
    END AS match_phase,

    SUM(total_runs) AS total_runs,

    ROUND(
        SUM(total_runs) /
        COUNT(DISTINCT CONCAT(match_id, '-', inning, '-', `over`)),
        2
    ) AS runs_per_over,

    COUNT(
        CASE
            WHEN dismissal_kind IN (
                'caught',
                'bowled',
                'lbw',
                'stumped',
                'caught and bowled',
                'hit wicket'
            )
            THEN 1
        END
    ) AS wickets

FROM deliveries
GROUP BY match_phase
ORDER BY
    CASE match_phase
        WHEN 'Powerplay' THEN 1
        WHEN 'Middle Overs' THEN 2
        ELSE 3
    END;


-- 5. Extras Analysis

SELECT
    'Wides' AS extras_type,
    SUM(wide_runs) AS total_runs,
    SUM(CASE WHEN wide_runs > 0 THEN 1 ELSE 0 END) AS delivery_records
FROM deliveries

UNION ALL

SELECT
    'No Balls',
    SUM(noball_runs),
    SUM(CASE WHEN noball_runs > 0 THEN 1 ELSE 0 END)
FROM deliveries

UNION ALL

SELECT
    'Byes',
    SUM(bye_runs),
    SUM(CASE WHEN bye_runs > 0 THEN 1 ELSE 0 END)
FROM deliveries

UNION ALL

SELECT
    'Leg Byes',
    SUM(legbye_runs),
    SUM(CASE WHEN legbye_runs > 0 THEN 1 ELSE 0 END)
FROM deliveries

UNION ALL

SELECT
    'Penalty',
    SUM(penalty_runs),
    SUM(CASE WHEN penalty_runs > 0 THEN 1 ELSE 0 END)
FROM deliveries;

-- =====================================================
-- SECTION 8: DATA VALIDATION
-- =====================================================

-- 1. Check total records in matches table

SELECT
    COUNT(*) AS total_matches
FROM matches;


-- 2. Check total records in deliveries table

SELECT
    COUNT(*) AS total_deliveries
FROM deliveries;


-- 3. Check for duplicate match IDs

SELECT
    id,
    COUNT(*) AS duplicate_count
FROM matches
GROUP BY id
HAVING COUNT(*) > 1;


-- 4. Check for missing or blank match winners

SELECT
    COUNT(*) AS missing_winners
FROM matches
WHERE winner IS NULL
   OR TRIM(winner) = ''; 
   
SELECT
    id,
    season,
    team1,
    team2,
    result,
    winner
FROM matches
WHERE TRIM(winner) = '';


-- 5. Check match results and winners

SELECT
    result,
    winner,
    COUNT(*) AS total_matches
FROM matches
GROUP BY result, winner
ORDER BY result, total_matches DESC;


-- 6. List all unique teams

SELECT team1 AS team
FROM matches

UNION

SELECT team2 AS team
FROM matches

ORDER BY team;

