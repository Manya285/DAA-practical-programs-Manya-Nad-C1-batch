# Program 26: Undirected graph

## Objective
Represent an undirected graph using adjacency lists.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
edges = [("A", "B"), ("A", "C"), ("B", "D")]
graph = {}
for u, v in edges:
    graph.setdefault(u, []).append(v)
    graph.setdefault(v, []).append(u)
for vertex, neighbours in graph.items():
    print(vertex, "->", neighbours)
```

## Sample Output
```text
A -> ['B', 'C']
B -> ['A', 'D']
C -> ['A']
D -> ['B']
```

## Source Code File
[Download/open the Python source](../programs/26_undirected_graph.py)
