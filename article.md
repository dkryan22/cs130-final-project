# Beyond the Box Score

Basketball success is often explained through physical size or the belief that defense wins championships. This investigation examines both ideas using historical player and team statistics.

## Does size matter?
![Height vs. Rebounds](images/height_vs_rebounds.png)
Height can influence a player's role, especially near the basket. However, scoring also depends on skill, opportunity and playing style. The analysis compares height with rebounds and points, and examines age, draft position and observed career length.

Player analysis: 10,718 eligible player-seasons. Height–rebounds r = 0.477; height–points r = -0.066. Draft pick–points r = -0.352. Highest mean scoring age among groups with at least 30 rows: 27. Height–observed seasons r = 0.063.

![Height and scoring](height_vs_points.png)
![Age and scoring](age_vs_performance.png)

## Does defense win?
![Offense and Defense Comparison](images/correlation_comparison.png)
Efficiency measures account for possessions rather than simply counting points. Comparing ratings relative to each season helps account for changes in league scoring. The analysis also matches playoff teams to their regular-season records.

Team analysis: 802 regular-season and 432 playoff team-seasons. Regular-season offense r = 0.767, defense r = 0.730. Playoff offense r = 0.505, defense r = 0.580. Among 432 matched qualifiers, regular-season offense vs playoff winning r = 0.335, defense r = 0.321. Rebounding and turnover correlations in the regular season: 0.420, -0.273.

![Playoff comparison](playoff_performance.png)

## What the results mean
The height–rebounding correlation of 0.477 supports the first hypothesis: taller players tend to collect more rebounds. In contrast, the height–scoring correlation of -0.066 is close to zero. Height alone is therefore a poor indicator of scoring. Earlier draft selections tend to score more, although draft position is not a guarantee of success. Age 27 had the highest average scoring in the eligible age groups; this is a cross-sectional comparison, not proof that every player peaks at 27. Height also has little linear association with the number of seasons observed.

The regular-season offense correlation (0.767) slightly exceeds defense (0.730). During the playoffs, the pattern reverses: defense (0.580) exceeds offense (0.505). However, when using regular-season ratings to predict playoff win fraction among qualifiers, offense (0.335) slightly exceeds defense (0.321). Thus, the results support a stronger contemporaneous defensive association in the playoffs, but do not establish that defense predicts championships better. Rebounding share is positively associated with regular-season winning, while turnover rate is negatively associated.

## Limitations and interpretation
These associations cannot establish causation. Player roles, minutes, injuries, opponent strength and playoff selection may influence results. Observed career length is limited by dataset coverage. The analysis tests relationships with win percentage, not a direct model of championship probability.

See [methodology](methodology.md) for data sources and cleaning decisions.
