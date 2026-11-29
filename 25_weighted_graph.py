"""Program 25: Weighted graph
Objective: Represent a weighted undirected graph using adjacency lists.
"""

graph = {
    "A": [("B", 4), ("C", 2)],
    "B": [("A", 4), ("C", 5)],
    "C": [("A", 2), ("B", 5)]
}
for vertex, edges in graph.items():
    print(vertex, "->", edges)
