"""Program 20: Graphs
Objective: Display a graph using an adjacency-list representation.
"""

graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}
for vertex, neighbours in graph.items():
    print(vertex, "->", ", ".join(neighbours))
