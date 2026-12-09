import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

# load data
edges = pd.read_csv("data/edges.csv")
profiles = pd.read_csv("data/profiles.csv")

# quick checks
print("edges:", len(edges))
print("duplicate edges:", edges.duplicated().sum())
print("self follows:", (edges["source"] == edges["target"]).sum())
print("accounts scraped:", len(profiles))

# build graph (A -> B means A follows B)
G = nx.DiGraph()
G.add_edges_from(zip(edges["source"], edges["target"]))
print("nodes:", G.number_of_nodes())
print("edges:", G.number_of_edges())

# importance scores
in_deg = dict(G.in_degree())
btw = nx.betweenness_centrality(G)

df = pd.DataFrame({
    "handle": list(G.nodes()),
    "followed_by": [in_deg[n] for n in G.nodes()],
    "betweenness": [btw[n] for n in G.nodes()],
})
df = df.sort_values("followed_by", ascending=False)
df.to_csv("output/centrality.csv", index=False)

top = df.head(10)
print(top)

# table figure
fig, ax = plt.subplots(figsize=(7, 3.5))
ax.axis("off")
t = top.copy()
t["betweenness"] = t["betweenness"].round(4)
ax.table(cellText=t.values, colLabels=t.columns, loc="center")
plt.savefig("figures/top10_table.png", dpi=200, bbox_inches="tight")
plt.close()

# bar chart of who is followed the most
top15 = df.head(15)
plt.figure(figsize=(8, 5))
plt.barh(top15["handle"][::-1], top15["followed_by"][::-1])
plt.xlabel("Followed by (out of 29 scraped traders)")
plt.title("Most followed Fomo accounts in my sample")
plt.tight_layout()
plt.savefig("figures/most_followed.png", dpi=200)
plt.close()

# network picture (only nodes followed by 3+ in sample so its readable)
keep = [n for n in G.nodes() if in_deg[n] >= 3 or n in set(profiles["handle"])]
H = G.subgraph(keep)
sizes = [in_deg[n] * 40 + 20 for n in H.nodes()]
pos = nx.spring_layout(H, seed=1, k=0.6)
plt.figure(figsize=(11, 9))
nx.draw_networkx_edges(H, pos, alpha=0.08, arrows=False)
nx.draw_networkx_nodes(H, pos, node_size=sizes)
labels = {n: n for n in top["handle"]}
nx.draw_networkx_labels(H, pos, labels=labels, font_size=9)
plt.axis("off")
plt.title("Fomo follow network (bigger = followed by more traders)")
plt.savefig("figures/network.png", dpi=200, bbox_inches="tight")
plt.close()
