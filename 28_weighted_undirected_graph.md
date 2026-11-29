# Program 28: Weighted Undirected graph

## Objective
Represent a weighted undirected graph.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
edges = [("A", "B", 4), ("A", "C", 2), ("B", "C", 3)]
graph = {}
for u, v, weight in edges:
    graph.setdefault(u, []).append((v, weight))
    graph.setdefault(v, []).append((u, weight))
for vertex, neighbours in graph.items():
    print(vertex, "->", neighbours)
```

## Sample Output
```text
A -> [('B', 4), ('C', 2)]
B -> [('A', 4), ('C', 3)]
C -> [('A', 2), ('B', 3)]
```

## Source Code File
[Download/open the Python source](../programs/28_weighted_undirected_graph.py)
