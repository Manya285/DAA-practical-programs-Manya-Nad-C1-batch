# Program 23: DFS

## Objective
Traverse a graph using Depth First Search.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "E"],
         "D": ["B"], "E": ["C"]}
visited = set()
def dfs(vertex):
    visited.add(vertex)
    print(vertex, end=" ")
    for neighbour in graph.get(vertex, []):
        if neighbour not in visited:
            dfs(neighbour)

start = input("Enter starting vertex (A-E): ").upper()
dfs(start)
print()
```

## Sample Output
```text
Enter starting vertex (A-E): A
A B D C E
```

## Source Code File
[Download/open the Python source](../programs/23_dfs.py)
