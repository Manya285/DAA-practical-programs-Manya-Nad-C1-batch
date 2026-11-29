# Program 37: Krushkals Algorithm

## Objective
Find a minimum spanning tree using Kruskal's algorithm.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
vertices = ["A", "B", "C", "D"]
edges = [(1, "B", "C"), (2, "A", "B"), (3, "A", "C"),
         (4, "B", "D"), (5, "C", "D")]
parent = {v: v for v in vertices}

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

mst, total = [], 0
for weight, u, v in sorted(edges):
    root_u, root_v = find(u), find(v)
    if root_u != root_v:
        parent[root_u] = root_v
        mst.append((u, v, weight))
        total += weight
print("MST edges:", mst)
print("Total weight:", total)
```

## Sample Output
```text
MST edges: [('B', 'C', 1), ('A', 'B', 2), ('B', 'D', 4)]
Total weight: 7
```

## Source Code File
[Download/open the Python source](../programs/37_krushkals_algorithm.py)
