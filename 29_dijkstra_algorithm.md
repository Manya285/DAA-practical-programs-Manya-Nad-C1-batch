# Program 29: Dijkstra Algorithm

## Objective
Find shortest paths from a source in a graph with non-negative weights.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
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
```

## Sample Output
```text
Distance from A to A: 0
Distance from A to B: 3
Distance from A to C: 1
Distance from A to D: 4
```

## Source Code File
[Download/open the Python source](../programs/29_dijkstra_algorithm.py)
