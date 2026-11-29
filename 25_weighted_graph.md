# Program 25: Weighted graph

## Objective
Represent a weighted undirected graph using adjacency lists.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
graph = {
    "A": [("B", 4), ("C", 2)],
    "B": [("A", 4), ("C", 5)],
    "C": [("A", 2), ("B", 5)]
}
for vertex, edges in graph.items():
    print(vertex, "->", edges)
```

## Sample Output
```text
A -> [('B', 4), ('C', 2)]
B -> [('A', 4), ('C', 5)]
C -> [('A', 2), ('B', 5)]
```

## Source Code File
[Download/open the Python source](../programs/25_weighted_graph.py)
