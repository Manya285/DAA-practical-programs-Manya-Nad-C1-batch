"""Program 29: Dijkstra Algorithm
Objective: Find shortest paths from a source in a graph with non-negative weights.
"""

import heapq

graph = {
    "A": [("B", 4), ("C", 1)],
    "B": [("A", 4), ("C", 2), ("D", 1)],
    "C": [("A", 1), ("B", 2), ("D", 5)],
    "D": [("B", 1), ("C", 5)]
}
source = "A"
dist = {v: float("inf") for v in graph}
dist[source] = 0
pq = [(0, source)]
while pq:
    d, u = heapq.heappop(pq)
    if d != dist[u]:
        continue
    for v, weight in graph[u]:
        new_dist = d + weight
        if new_dist < dist[v]:
            dist[v] = new_dist
            heapq.heappush(pq, (new_dist, v))
for vertex, distance in dist.items():
    print(f"Distance from {source} to {vertex}: {distance}")
