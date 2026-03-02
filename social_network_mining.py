# Problem Statement: Influencer Identification and Community Detection in Social Networks
# Dataset: Zachary's Karate Club Network (Built-in standard dataset)
# Author: [Your Name]
# Course Code: PECIT602B

import networkx as nx
from networkx.algorithms.community import greedy_modularity_communities

# 1. Load the Dataset
# Using the standard Zachary's Karate Club graph for social network mining
print("Loading Social Network Dataset...")
G = nx.karate_club_graph()

print(f"Network Details -> Nodes (Users): {G.number_of_nodes()}, Edges (Connections): {G.number_of_edges()}\n")

# 2. Influencer Identification (Centrality Analysis)
print("--- INFLUENCER MINING ---")

# Calculate Degree Centrality (Who has the most direct friends?)
degree_centrality = nx.degree_centrality(G)
# Sort to find top 3 influencers by degree
top_degree = sorted(degree_centrality.items(), key=lambda x: x[1], reverse=True)[:3]
print("Top 3 Influencers (Degree Centrality - Direct Reach):")
for node, score in top_degree:
    print(f"User Node {node}: Score = {score:.3f}")

# Calculate Betweenness Centrality (Who controls the flow of information?)
betweenness_centrality = nx.betweenness_centrality(G)
# Sort to find top 3 influencers by betweenness
top_betweenness = sorted(betweenness_centrality.items(), key=lambda x: x[1], reverse=True)[:3]
print("\nTop 3 Information Brokers (Betweenness Centrality - Network Bridges):")
for node, score in top_betweenness:
    print(f"User Node {node}: Score = {score:.3f}")

# 3. Community Detection (Modularity Maximization)
print("\n--- COMMUNITY DETECTION ---")
# Find communities using greedy modularity maximization
communities = list(greedy_modularity_communities(G))

print(f"Algorithm detected {len(communities)} distinct communities within the network.")
for i, community in enumerate(communities):
    print(f"Community {i+1} (Size: {len(community)} users): {sorted(list(community))}")

# 4. Conclusion output
print("\nAnalysis Complete: The data mining model successfully identified key nodes (0 and 33) and partitioned the network.")