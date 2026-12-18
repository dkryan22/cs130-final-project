# Research methodology

Player data: [NBA Players Data](https://www.kaggle.com/datasets/justinas/nba-players-data) (CSV supplied by the student). Team data: [Brescou NBA statistics](https://github.com/Brescou/NBA-dataset-stats-player-team) (four CSVs supplied by the student).

Player-season rows are deduplicated by name and season; performance comparisons require 20 games. Numeric conversion excludes invalid draft numbers from draft analysis only. Age groups require 30 observations. Career length is observed seasons only, with possible name collisions and boundary censoring. Team-season rows are deduplicated by ID and season. Ratings are centered within season; defense is reversed. Pearson correlations compare linear associations. Playoff qualification creates selection bias. Repeated players and teams are not independent; no significance or causal claims are made. Minutes and position are not controlled.

Traditional team statistics are joined by team ID and season for supplemental correlations with rebounds, assists and turnovers. All five supplied CSV files are included.
