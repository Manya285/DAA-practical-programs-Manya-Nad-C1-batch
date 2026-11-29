"""Program 37: Krushkals Algorithm
Objective: Find a minimum spanning tree using Kruskal's algorithm.
"""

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
