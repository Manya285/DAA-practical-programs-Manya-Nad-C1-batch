# Program 22: BFS

## Objective
Traverse a graph using Breadth First Search.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
from collections import deque

graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "E"],
         "D": ["B"], "E": ["C"]}
start = input("Enter starting vertex (A-E): ").upper()
visited = {start}
queue = deque([start])
while queue:
    vertex = queue.popleft()
    print(vertex, end=" ")
    for neighbour in graph.get(vertex, []):
        if neighbour not in visited:
            visited.add(neighbour)
            queue.append(neighbour)
print()
```

## Sample Output
```text
Enter starting vertex (A-E): A
A B C D E
```

## Source Code File
[Download/open the Python source](../programs/22_bfs.py)
