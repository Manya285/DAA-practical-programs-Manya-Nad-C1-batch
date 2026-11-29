# Program 30: Bell-Man Ford Algorithm

## Objective
Find shortest paths using Bellman-Ford, including negative edge weights when no reachable negative cycle exists.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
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
```

## Sample Output
```text
A : 0
B : 4
C : 2
D : 5
```

## Source Code File
[Download/open the Python source](../programs/30_bellman_ford_algorithm.py)
