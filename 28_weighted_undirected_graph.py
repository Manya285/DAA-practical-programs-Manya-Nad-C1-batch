"""Program 28: Weighted Undirected graph
Objective: Represent a weighted undirected graph.
"""

edges = [("A", "B", 4), ("A", "C", 2), ("B", "C", 3)]
graph = {}
for u, v, weight in edges:
    graph.setdefault(u, []).append((v, weight))
    graph.setdefault(v, []).append((u, weight))
for vertex, neighbours in graph.items():
    print(vertex, "->", neighbours)
