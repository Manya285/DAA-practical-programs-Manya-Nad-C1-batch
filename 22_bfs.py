"""Program 22: BFS
Objective: Traverse a graph using Breadth First Search.
"""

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
