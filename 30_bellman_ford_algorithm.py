"""Program 30: Bell-Man Ford Algorithm
Objective: Find shortest paths using Bellman-Ford, including negative edge weights when no reachable negative cycle exists.
"""

vertices = ["A", "B", "C", "D"]
edges = [("A", "B", 4), ("A", "C", 5), ("B", "C", -2),
         ("C", "D", 3), ("B", "D", 4)]
source = "A"
dist = {v: float("inf") for v in vertices}
dist[source] = 0
for _ in range(len(vertices) - 1):
    for u, v, w in edges:
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            dist[v] = dist[u] + w
negative_cycle = any(
    dist[u] != float("inf") and dist[u] + w < dist[v]
    for u, v, w in edges
)
if negative_cycle:
    print("Negative weight cycle detected")
else:
    for v in vertices:
        print(v, ":", dist[v])
