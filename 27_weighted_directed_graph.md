# Program 27: Weighted Directed graph

## Objective
Represent a weighted directed graph.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
graph = {
    "A": [("B", 5), ("C", 2)],
    "B": [("C", 1)],
    "C": []
}
for vertex, edges in graph.items():
    print(vertex, "->", edges)
```

## Sample Output
```text
A -> [('B', 5), ('C', 2)]
B -> [('C', 1)]
C -> []
```

## Source Code File
[Download/open the Python source](../programs/27_weighted_directed_graph.py)
