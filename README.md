# Beyond the Box Score: What Determines Success in Basketball?

A CS130 data investigation into player characteristics and team efficiency.

## Explore the project
- [Investigative article](article.md)
- [Player analysis](player_analysis.ipynb)
- [Team analysis](team_analysis.ipynb)
- [Research ideas](ideas.md)
- [Methodology and sources](methodology.md)

## Findings
Player analysis: 10,718 eligible player-seasons. Height–rebounds r = 0.477; height–points r = -0.066. Draft pick–points r = -0.352. Highest mean scoring age among groups with at least 30 rows: 27. Height–observed seasons r = 0.063.

Team analysis: 802 regular-season and 432 playoff team-seasons. Regular-season offense r = 0.767, defense r = 0.730. Playoff offense r = 0.505, defense r = 0.580. Among 432 matched qualifiers, regular-season offense vs playoff winning r = 0.335, defense r = 0.321. Rebounding and turnover correlations in the regular season: 0.420, -0.273.

## Visualizations
![Height and rebounds](images/height_vs_rebounds.png)
![Offense and defense](images/correlation_comparison.png)

## Reproduce
Run `pip install -r requirements.txt` then `python run_project.py` from this folder. The notebooks download the CSVs if missing and generate the graphs and results.
