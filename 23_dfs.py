"""Program 23: DFS
Objective: Traverse a graph using Depth First Search.
"""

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
