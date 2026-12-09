# Fomo follow network (INST414 Module 1)

Which Fomo traders are the most influential based on who follows who.

- `collect.js` - console script i ran on fomo.family profile pages to grab each trader's Following list
- `data/edges.csv` - source follows target (1,646 edges)
- `data/profiles.csv` - the 35 traders i scraped, with their follower/following counts
- `analysis.py` - builds the graph with networkx, finds in-degree and betweenness, makes the charts
- `output/centrality.csv` - scores for every account
- `figures/` - charts used in the Medium post

Run: `pip install pandas networkx matplotlib` then `python analysis.py`

Data collected from fomo.family on Dec 8, 2026.
