# Program 21: Graphs2

## Objective
Create and display an adjacency matrix for a graph.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
vertices = ["A", "B", "C", "D"]
edges = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D")]
matrix = [[0] * len(vertices) for _ in vertices]
for u, v in edges:
    i, j = vertices.index(u), vertices.index(v)
    matrix[i][j] = matrix[j][i] = 1

print("  " + " ".join(vertices))
for name, row in zip(vertices, matrix):
    print(name, row)
```

## Sample Output
```text
  A B C D
A [0, 1, 1, 0]
B [1, 0, 0, 1]
C [1, 0, 0, 1]
D [0, 1, 1, 0]
```

## Source Code File
[Download/open the Python source](../programs/21_graphs2.py)
