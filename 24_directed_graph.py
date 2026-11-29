"""Program 24: Directed graph
Objective: Represent and display a directed graph.
"""

graph = {"A": ["B", "C"], "B": ["C"], "C": ["A"], "D": []}
for vertex, outgoing in graph.items():
    print(f"{vertex} -> {outgoing}")
