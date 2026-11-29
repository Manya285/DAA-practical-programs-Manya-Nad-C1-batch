"""Program 21: Graphs2
Objective: Create and display an adjacency matrix for a graph.
"""

vertices = ["A", "B", "C", "D"]
edges = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D")]
matrix = [[0] * len(vertices) for _ in vertices]
for u, v in edges:
    i, j = vertices.index(u), vertices.index(v)
    matrix[i][j] = matrix[j][i] = 1

print("  " + " ".join(vertices))
for name, row in zip(vertices, matrix):
    print(name, row)
