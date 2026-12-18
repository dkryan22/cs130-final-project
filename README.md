# Beyond the Box Score: What Determines Success in Basketball?

An investigation into individual player performance and the importance of offensive and defensive efficiency in the NBA.

## Project Overview

This project uses historical NBA data to investigate two aspects of basketball performance:

- Individual Performance: Examining the relationship between player height, age, draft position and performance.
- Team Performance: Investigating whether offensive or defensive efficiency is more strongly associated with winning.

## Explore the Project

| Project Component | Description |
|---|---|
| [Investigative Article](article.md) | Research findings and interpretation |
| [Research Methodology](methodology.md) | Data collection and analytical procedures |
| [Player Analysis](player_analysis.ipynb) | Individual player statistics and visualizations |
| [Team Analysis](team_analysis.ipynb) | Team performance and statistical analysis |
| [Research Ideas](ideas.md) | Research questions and hypotheses |

## Key Findings

### Individual Player Performance

- Analyzed 10,718 eligible player-season records.
- Player height had a moderate positive correlation with rebounding (0.477).
- Height had a very weak correlation with scoring (-0.066).
- Height had a very weak correlation with observed career length (0.063).
- Age 27 had the highest average scoring in the analyzed sample.
- Draft position had a negative correlation with scoring (-0.352).

![Height vs Rebounds](height_vs_rebounds.png)

![Age vs Performance](age_vs_performance.png)

### Team Performance: Offense vs Defense

- Offensive efficiency had a correlation of 0.767 with regular-season winning.
- Defensive strength had a correlation of 0.730 with regular-season winning.
- During the playoffs, offensive efficiency had a correlation of 0.505 with winning.
- Defensive strength had a playoff correlation of 0.580 with winning.
- These results suggest that defense may become relatively more important during the playoffs, although correlation does not establish causation.

![Offense vs Winning](offense_vs_wins.png)

![Defense vs Winning](defense_vs_wins.png)

![Correlation Comparison](correlation_comparison.png)

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebooks
- GitHub
- Markdown

## Data Sources

- [NBA Players Data](https://www.kaggle.com/datasets/justinas/nba-players-data)
- [NBA Team and Player Statistics](https://github.com/Brescou/NBA-dataset-stats-player-team)

## About This Project

This project was developed as a CS130 final investigation. Its purpose is to apply programming, statistical analysis and data visualization to real-world basketball questions and communicate the results through evidence-based research.
