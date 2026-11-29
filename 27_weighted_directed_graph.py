"""Program 27: Weighted Directed graph
Objective: Represent a weighted directed graph.
"""

graph = {
    "A": [("B", 5), ("C", 2)],
    "B": [("C", 1)],
    "C": []
}
for vertex, edges in graph.items():
    print(vertex, "->", edges)
