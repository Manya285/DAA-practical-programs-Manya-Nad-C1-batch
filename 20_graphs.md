# Program 20: Graphs

## Objective
Display a graph using an adjacency-list representation.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}
for vertex, neighbours in graph.items():
    print(vertex, "->", ", ".join(neighbours))
```

## Sample Output
```text
A -> B, C
B -> A, D
C -> A, D
D -> B, C
```

## Source Code File
[Download/open the Python source](../programs/20_graphs.py)
