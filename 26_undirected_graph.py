"""Program 26: Undirected graph
Objective: Represent an undirected graph using adjacency lists.
"""

edges = [("A", "B"), ("A", "C"), ("B", "D")]
graph = {}
for u, v in edges:
    graph.setdefault(u, []).append(v)
    graph.setdefault(v, []).append(u)
for vertex, neighbours in graph.items():
    print(vertex, "->", neighbours)
