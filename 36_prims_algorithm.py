"""Program 36: Prims Algorithm
Objective: Find a minimum spanning tree using Prim's algorithm.
"""

import heapq

graph = {
    "A": [("B", 2), ("C", 3)],
    "B": [("A", 2), ("C", 1), ("D", 4)],
    "C": [("A", 3), ("B", 1), ("D", 5)],
    "D": [("B", 4), ("C", 5)]
}
start = "A"
visited = {start}
heap = [(w, start, v) for v, w in graph[start]]
heapq.heapify(heap)
mst, total = [], 0
while heap and len(visited) < len(graph):
    weight, u, v = heapq.heappop(heap)
    if v in visited:
        continue
    visited.add(v)
    mst.append((u, v, weight))
    total += weight
    for nxt, w in graph[v]:
        if nxt not in visited:
            heapq.heappush(heap, (w, v, nxt))
print("MST edges:", mst)
print("Total weight:", total)
