# Program 24: Directed graph

## Objective
Represent and display a directed graph.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
graph = {"A": ["B", "C"], "B": ["C"], "C": ["A"], "D": []}
for vertex, outgoing in graph.items():
    print(f"{vertex} -> {outgoing}")
```

## Sample Output
```text
A -> ['B', 'C']
B -> ['C']
C -> ['A']
D -> []
```

## Source Code File
[Download/open the Python source](../programs/24_directed_graph.py)
