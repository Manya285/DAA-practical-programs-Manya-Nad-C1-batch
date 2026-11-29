# DESIGN AND ANALYSIS OF ALGORITHMS (DAA)
## Practical File

**Student Name:** Manya Nad  
**Enrollment Number:** 240148  
**Faculty Name:** Dr. P.K Bishnoi  

---

## INDEX

| S. No. | Program | Link |
|---:|---|---|
| 1 | Printing Table | [Program 1](01_printing_table.md) |
| 2 | Allocation of Grades | [Program 2](02_allocation_of_grades.md) |
| 3 | Largest of Three Numbers | [Program 3](03_largest_of_three_numbers.md) |
| 4 | Prime Number Check | [Program 4](04_prime_number_check.md) |
| 5 | Fibonacci Series without Recursion | [Program 5](05_fibonacci_without_recursion.md) |
| 6 | Fibonacci Series with Recursion | [Program 6](06_fibonacci_with_recursion.md) |
| 7 | Factorial of a Number without Recursion | [Program 7](07_factorial_without_recursion.md) |
| 8 | Factorial using Recursion | [Program 8](08_factorial_with_recursion.md) |
| 9 | Testing of Constraints | [Program 9](09_testing_of_constraints.md) |
| 10 | Graphs using matplotlib and pyplot | [Program 10](10_graphs_matplotlib_pyplot.md) |
| 11 | Complexity using math module | [Program 11](11_complexity_using_math_module.md) |
| 12 | Complexity Analysis | [Program 12](12_complexity_analysis.md) |
| 13 | Linear Search | [Program 13](13_linear_search.md) |
| 14 | Binary Search | [Program 14](14_binary_search.md) |
| 15 | Insertion Sort | [Program 15](15_insertion_sort.md) |
| 16 | Merge Sort | [Program 16](16_merge_sort.md) |
| 17 | Quick Sort | [Program 17](17_quick_sort.md) |
| 18 | Bubble Sort | [Program 18](18_bubble_sort.md) |
| 19 | Selection Sort | [Program 19](19_selection_sort.md) |
| 20 | Graphs | [Program 20](20_graphs.md) |
| 21 | Graphs2 | [Program 21](21_graphs2.md) |
| 22 | BFS | [Program 22](22_bfs.md) |
| 23 | DFS | [Program 23](23_dfs.md) |
| 24 | Directed graph | [Program 24](24_directed_graph.md) |
| 25 | Weighted graph | [Program 25](25_weighted_graph.md) |
| 26 | Undirected graph | [Program 26](26_undirected_graph.md) |
| 27 | Weighted Directed graph | [Program 27](27_weighted_directed_graph.md) |
| 28 | Weighted Undirected graph | [Program 28](28_weighted_undirected_graph.md) |
| 29 | Dijkstra Algorithm | [Program 29](29_dijkstra_algorithm.md) |
| 30 | Bell-Man Ford Algorithm | [Program 30](30_bellman_ford_algorithm.md) |
| 31 | Execution Time | [Program 31](31_execution_time.md) |
| 32 | Memory Used | [Program 32](32_memory_used.md) |
| 33 | Array Creation | [Program 33](33_array_creation.md) |
| 34 | Insert Element at Position | [Program 34](34_insert_element_at_position.md) |
| 35 | Delete element from Position | [Program 35](35_delete_element_from_position.md) |
| 36 | Prims Algorithm | [Program 36](36_prims_algorithm.md) |
| 37 | Krushkals Algorithm | [Program 37](37_krushkals_algorithm.md) |
| 38 | Knapsack Problem | [Program 38](38_knapsack_problem.md) 

---

# PROGRAMS

## Program 1: Printing Table

**Objective:** Print the multiplication table of a given number.

### Python Program
```python
n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
```

### Sample Output
```text
Enter a number: 5
5 x 1 = 5
5 x 2 = 10
...
5 x 10 = 50
```

---

## Program 2: Allocation of Grades

**Objective:** Allocate a grade according to the marks entered by the user.

### Python Program
```python
marks = float(input("Enter marks (0-100): "))
if not 0 <= marks <= 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
else:
    print("Grade: F")
```

### Sample Output
```text
Enter marks (0-100): 86
Grade: B
```

---

## Program 3: Largest of Three Numbers

**Objective:** Find the largest among three numbers.

### Python Program
```python
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
largest = max(a, b, c)
print("Largest number:", largest)
```

### Sample Output
```text
Enter first number: 12
Enter second number: 25
Enter third number: 9
Largest number: 25.0
```

---

## Program 4: Prime Number Check

**Objective:** Check whether a number is prime or not.

### Python Program
```python
n = int(input("Enter a number: "))
if n <= 1:
    print("Not a Prime Number")
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")
```

### Sample Output
```text
Enter a number: 17
Prime Number
```

---

## Program 5: Fibonacci Series without Recursion

**Objective:** Generate Fibonacci series using iteration.

### Python Program
```python
n = int(input("Enter number of terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()
```

### Sample Output
```text
Enter number of terms: 7
0 1 1 2 3 5 8
```
---

## Program 6: Fibonacci Series with Recursion

**Objective:** Generate Fibonacci numbers using a recursive function.

### Python Program
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

terms = int(input("Enter number of terms: "))
for i in range(terms):
    print(fibonacci(i), end=" ")
print()
```

### Sample Output
```text
Enter number of terms: 7
0 1 1 2 3 5 8
```

---

## Program 7: Factorial of a Number without Recursion

**Objective:** Calculate factorial using a loop.

### Python Program
```python
n = int(input("Enter a non-negative integer: "))
if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print("Factorial:", fact)
```

### Sample Output
```text
Enter a non-negative integer: 5
Factorial: 120
```

---

## Program 8: Factorial using Recursion

**Objective:** Calculate factorial using recursion.

### Python Program
```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

n = int(input("Enter a non-negative integer: "))
if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial:", factorial(n))
```

### Sample Output
```text
Enter a non-negative integer: 5
Factorial: 120
```

---

## Program 9: Testing of Constraints

**Objective:** Validate input values against simple constraints.

### Python Program
```python
age = int(input("Enter age: "))
marks = float(input("Enter marks (0-100): "))
if age >= 18 and 0 <= marks <= 100:
    print("All constraints satisfied")
else:
    print("Constraint violation")
```

### Sample Output
```text
Enter age: 20
Enter marks (0-100): 78
All constraints satisfied
```
---

# Program 10: Graphs using Matplotlib and Pyplot

## Objective
Plot a line graph using Matplotlib pyplot.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [1, 4, 9, 16, 25]

plt.plot(x, y, marker="o", label="y = x²")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.title("Simple Line Graph")
plt.legend()
plt.grid(True)
plt.show()
```

## Sample Output

Output: A line graph of y = x² is displayed.

![Program 10 Output](program10_output.png)

## Source Code File

[Download/open the Python source](10_graphs_matplotlib_pyplot.py)

---
---

# Program 11: Complexity using Math Module

## Objective
Use the math module to calculate common growth values.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
import math

n = int(input("Enter a positive integer n: "))
if n <= 0:
    print("Please enter a positive integer")
else:
    print("log2(n):", math.log2(n))
    print("n log2(n):", n * math.log2(n))
    print("n squared:", n ** 2)
    print("2 to power n:", 2 ** n)
```

## Sample Output
```text
Enter a positive integer n: 8
log2(n): 3.0
n log2(n): 24.0
n squared: 64
2 to power n: 256
```

## Source Code File

[Download/open the Python source](11_complexity_using_math_module.py)

---
---

# Program 12: Complexity Analysis

## Objective
Demonstrate linear-time and quadratic-time operations by counting iterations.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
n = int(input("Enter n: "))
linear_count = 0
for i in range(n):
    linear_count += 1

quadratic_count = 0
for i in range(n):
    for j in range(n):
        quadratic_count += 1

print("Linear loop operations:", linear_count)
print("Nested loop operations:", quadratic_count)
```

## Sample Output
```text
Enter n: 4
Linear loop operations: 4
Nested loop operations: 16
```

## Source Code File
[12_complexity_analysis.py](12_complexity_analysis.py)

---

# Program 13: Linear Search

## Objective
Search for an element by checking each list item.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
key = int(input("Enter element to search: "))
for i, value in enumerate(arr):
    if value == key:
        print("Element found at index", i)
        break
else:
    print("Element not found")
```

## Sample Output
```text
Enter elements: 10 20 30 40
Enter element to search: 30
Element found at index 2
```

## Source Code File
[13_linear_search.py](13_linear_search.py)

---

# Program 14: Binary Search

## Objective
Search for an element in a sorted list using binary search.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
arr = list(map(int, input("Enter sorted elements: ").split()))
key = int(input("Enter element to search: "))
low, high = 0, len(arr) - 1
found = -1
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == key:
        found = mid
        break
    elif arr[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
if found != -1:
    print("Element found at index", found)
else:
    print("Element not found")
```

## Sample Output
```text
Enter sorted elements: 10 20 30 40 50
Enter element to search: 40
Element found at index 3
```

## Source Code File
[14_binary_search.py](14_binary_search.py)

---

# Program 15: Insertion Sort

## Objective
Sort a list using insertion sort.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print("Sorted list:", arr)
```

## Sample Output
```text
Enter elements: 5 2 4 1 3
Sorted list: [1, 2, 3, 4, 5]
```

## Source Code File
[15_insertion_sort.py](15_insertion_sort.py)

---

# Program 16: Merge Sort

## Objective
Sort a list using the divide-and-conquer merge sort algorithm.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]

arr = list(map(int, input("Enter elements: ").split()))
print("Sorted list:", merge_sort(arr))
```

## Sample Output
```text
Enter elements: 8 3 5 1 9
Sorted list: [1, 3, 5, 8, 9]
```

## Source Code File
[16_merge_sort.py](16_merge_sort.py)

---

# Program 17: Quick Sort

## Objective
Sort a list using quick sort.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    smaller = [x for x in arr[:-1] if x <= pivot]
    greater = [x for x in arr[:-1] if x > pivot]
    return quick_sort(smaller) + [pivot] + quick_sort(greater)

arr = list(map(int, input("Enter elements: ").split()))
print("Sorted list:", quick_sort(arr))
```

## Sample Output
```text
Enter elements: 7 2 9 4 1
Sorted list: [1, 2, 4, 7, 9]
```

## Source Code File
[17_quick_sort.py](17_quick_sort.py)

---

# Program 18: Bubble Sort

## Objective
Sort a list by repeatedly swapping adjacent out-of-order elements.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
n = len(arr)
for i in range(n):
    swapped = False
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            swapped = True
    if not swapped:
        break
print("Sorted list:", arr)
```

## Sample Output
```text
Enter elements: 5 1 4 2 8
Sorted list: [1, 2, 4, 5, 8]
```

## Source Code File
[18_bubble_sort.py](18_bubble_sort.py)

---
---

# Program 19: Selection Sort

## Objective
Sort a list by repeatedly selecting the minimum remaining element.

## Algorithm
1. Start the program.
2. Take the required input.
3. Find the minimum element in the unsorted portion.
4. Swap it with the first unsorted element.
5. Repeat until the list is sorted.

## Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
for i in range(len(arr)):
    min_index = i
    for j in range(i + 1, len(arr)):
        if arr[j] < arr[min_index]:
            min_index = j
    arr[i], arr[min_index] = arr[min_index], arr[i]
print("Sorted list:", arr)
```

## Sample Output
```text
Enter elements: 64 25 12 22 11
Sorted list: [11, 12, 22, 25, 64]
```

## Source Code File
[19_selection_sort.py](19_selection_sort.py)

---

# Program 20: Graphs

## Objective
Display a graph using an adjacency-list representation.

## Python Program
```python
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}
for vertex, neighbours in graph.items():
    print(vertex, "->", ", ".join(neighbours))
```

## Sample Output
```text
A -> B, C
B -> A, D
C -> A, D
D -> B, C
```

## Source Code File
[20_graphs.py](programs/20_graphs.py)

---

# Program 21: Graphs2

## Objective
Create and display an adjacency matrix for a graph.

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
[21_graphs2.py](21_graphs2.py)

---

# Program 22: BFS

## Objective
Traverse a graph using Breadth First Search.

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
[22_bfs.py](22_bfs.py)

---
---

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
[23_dfs.py](23_dfs.py)

---

# Program 24: Directed Graph

## Objective
Represent and display a directed graph.

## Algorithm
1. Start the program.
2. Define the directed graph.
3. Display each vertex and its outgoing edges.
4. Stop.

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
[24_directed_graph.py](24_directed_graph.py)

---

# Program 25: Weighted Graph

## Objective
Represent a weighted undirected graph using adjacency lists.

## Algorithm
1. Start the program.
2. Define the weighted graph.
3. Store vertices with their neighbours and weights.
4. Display the graph.
5. Stop.

## Python Program
```python
graph = {
    "A": [("B", 4), ("C", 2)],
    "B": [("A", 4), ("C", 5)],
    "C": [("A", 2), ("B", 5)]
}
for vertex, edges in graph.items():
    print(vertex, "->", edges)
```

## Sample Output
```text
A -> [('B', 4), ('C', 2)]
B -> [('A', 4), ('C', 5)]
C -> [('A', 2), ('B', 5)]
```

## Source Code File
[25_weighted_graph.py](25_weighted_graph.py)

---

# Program 26: Undirected Graph

## Objective
Represent an undirected graph using adjacency lists.

## Algorithm
1. Start the program.
2. Define the edges of the graph.
3. Add each edge in both directions.
4. Display the adjacency list.
5. Stop.

## Python Program
```python
edges = [("A", "B"), ("A", "C"), ("B", "D")]
graph = {}
for u, v in edges:
    graph.setdefault(u, []).append(v)
    graph.setdefault(v, []).append(u)
for vertex, neighbours in graph.items():
    print(vertex, "->", neighbours)
```

## Sample Output
```text
A -> ['B', 'C']
B -> ['A', 'D']
C -> ['A']
D -> ['B']
```

## Source Code File
[26_undirected_graph.py](26_undirected_graph.py)

---

# Program 27: Weighted Directed Graph

## Objective
Represent a weighted directed graph.

## Algorithm
1. Start the program.
2. Define vertices and weighted directed edges.
3. Store outgoing edges with their weights.
4. Display the graph.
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
[27_weighted_directed_graph.py](27_weighted_directed_graph.py)

---
## Program 28: Weighted Undirected Graph

### Objective
Represent a weighted undirected graph.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
```python
edges = [("A", "B", 4), ("A", "C", 2), ("B", "C", 3)]
graph = {}
for u, v, weight in edges:
    graph.setdefault(u, []).append((v, weight))
    graph.setdefault(v, []).append((u, weight))
for vertex, neighbours in graph.items():
    print(vertex, "->", neighbours)
```

### Sample Output
```text
A -> [('B', 4), ('C', 2)]
B -> [('A', 4), ('C', 3)]
C -> [('A', 2), ('B', 3)]
```

### Source Code File
[Download/open the Python source](28_weighted_undirected_graph.py)

## Program 29: Dijkstra Algorithm

### Objective
Find shortest paths from a source in a graph with non-negative weights.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
```python
import heapq
graph = {
    "A": [("B", 4), ("C", 1)],
    "B": [("A", 4), ("C", 2), ("D", 1)],
    "C": [("A", 1), ("B", 2), ("D", 5)],
    "D": [("B", 1), ("C", 5)]
}
source = "A"
dist = {v: float("inf") for v in graph}
dist[source] = 0
pq = [(0, source)]
while pq:
    d, u = heapq.heappop(pq)
    if d != dist[u]:
        continue
    for v, weight in graph[u]:
        new_dist = d + weight
        if new_dist < dist[v]:
            dist[v] = new_dist
            heapq.heappush(pq, (new_dist, v))
for vertex, distance in dist.items():
    print(f"Distance from {source} to {vertex}: {distance}")
```

### Sample Output
```text
Distance from A to A: 0
Distance from A to B: 3
Distance from A to C: 1
Distance from A to D: 4
```

### Source Code File
[29_dijkstra_algorithm.py](29_dijkstra_algorithm.py)

---

## Program 29: Dijkstra Algorithm

### Objective
Find shortest paths from a source in a graph with non-negative weights.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
```python
import heapq
graph = {
    "A": [("B", 4), ("C", 1)],
    "B": [("A", 4), ("C", 2), ("D", 1)],
    "C": [("A", 1), ("B", 2), ("D", 5)],
    "D": [("B", 1), ("C", 5)]
}
source = "A"
dist = {v: float("inf") for v in graph}
dist[source] = 0
pq = [(0, source)]
while pq:
    d, u = heapq.heappop(pq)
    if d != dist[u]:
        continue
    for v, weight in graph[u]:
        new_dist = d + weight
        if new_dist < dist[v]:
            dist[v] = new_dist
            heapq.heappush(pq, (new_dist, v))
for vertex, distance in dist.items():
    print(f"Distance from {source} to {vertex}: {distance}")
```

### Sample Output
```text
Distance from A to A: 0
Distance from A to B: 3
Distance from A to C: 1
Distance from A to D: 4
```

### Source Code File
[29_dijkstra_algorithm.py](29_dijkstra_algorithm.py)

---

## Program 30: Bell-Man Ford Algorithm

### Objective
Find shortest paths using Bellman-Ford, including negative edge weights when no reachable negative cycle exists.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
```python
vertices = ["A", "B", "C", "D"]
edges = [("A", "B", 4), ("A", "C", 5), ("B", "C", -2),
         ("C", "D", 3), ("B", "D", 4)]
source = "A"
dist = {v: float("inf") for v in vertices}
dist[source] = 0
for _ in range(len(vertices) - 1):
    for u, v, w in edges:
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            dist[v] = dist[u] + w
negative_cycle = any(
    dist[u] != float("inf") and dist[u] + w < dist[v]
    for u, v, w in edges
)
if negative_cycle:
    print("Negative weight cycle detected")
else:
    for v in vertices:
        print(v, ":", dist[v])
```

### Sample Output
```text
A : 0
B : 4
C : 2
D : 5
```

### Source Code File
[30_bellman_ford_algorithm.py](30_bellman_ford_algorithm.py)

---

## Program 31: Execution Time

### Objective
Measure the execution time of a sample operation.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
```python
import time

start = time.perf_counter()
total = 0
for i in range(1, 1_000_001):
    total += i
end = time.perf_counter()
print("Sum:", total)
print("Execution time:", end - start, "seconds")
```

### Sample Output
```text
Sum: 500000500000
Execution time: (depends on computer) seconds
```

### Source Code File
[31_execution_time.py](31_execution_time.py)
## Program 32: Memory Used

### Objective
Estimate Python memory allocation for a sample operation using tracemalloc.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
```python
import tracemalloc

tracemalloc.start()
numbers = [i for i in range(10000)]
current, peak = tracemalloc.get_traced_memory()
print("Current memory:", current, "bytes")
print("Peak memory:", peak, "bytes")
tracemalloc.stop()
```

### Sample Output
```text
Current memory: (depends on Python runtime) bytes
Peak memory: (depends on Python runtime) bytes
```

### Source Code File
[Download/open the Python source](32_memory_used.py)

---

## Program 33: Array Creation

### Objective
Create and display an array using Python's array module.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
```python
from array import array

arr = array("i", [10, 20, 30, 40, 50])
print("Array:", arr)
print("First element:", arr[0])
print("Length:", len(arr))
```

### Sample Output
```text
Array: array('i', [10, 20, 30, 40, 50])
First element: 10
Length: 5
```

### Source Code File
[Download/open the Python source](33_array_creation.py)

## Program 34: Insert Element at Position

### Objective
Insert an element at a specified position in a list.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
value = int(input("Enter value to insert: "))
position = int(input("Enter position (0-based): "))
if 0 <= position <= len(arr):
    arr.insert(position, value)
    print("Updated list:", arr)
else:
    print("Invalid position")
```

### Sample Output
```text
Enter elements: 10 20 40
Enter value to insert: 30
Enter position (0-based): 2
Updated list: [10, 20, 30, 40]
```

### Source Code File
[Download/open the Python source](34_insert_element_at_position.py)

---

## Program 35: Delete element from Position

### Objective
Delete an element from a specified position in a list.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
position = int(input("Enter position (0-based): "))
if 0 <= position < len(arr):
    deleted = arr.pop(position)
    print("Deleted element:", deleted)
    print("Updated list:", arr)
else:
    print("Invalid position")
```

### Sample Output
```text
Enter elements: 10 20 30 40
Enter position (0-based): 2
Deleted element: 30
Updated list: [10, 20, 40]
```

### Source Code File
[Download/open the Python source](35_delete_element_from_position.py)
## Program 36: Prims Algorithm

### Objective
Find a minimum spanning tree using Prim's algorithm.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
```python
import heapq
graph = {
    "A": [("B", 2), ("C", 3)],
    "B": [("A", 2), ("C", 1), ("D", 4)],
    "C": [("A", 3), ("B", 1), ("D", 5)],
    "D": [("B", 4), ("C", 5)]
}
start = "A"
visited = {start}
heap = [(w, start, v) for v, w in graph[start]]
heapq.heapify(heap)
mst, total = [], 0
while heap and len(visited) < len(graph):
    weight, u, v = heapq.heappop(heap)
    if v in visited:
        continue
    visited.add(v)
    mst.append((u, v, weight))
    total += weight
    for nxt, w in graph[v]:
        if nxt not in visited:
            heapq.heappush(heap, (w, v, nxt))
print("MST edges:", mst)
print("Total weight:", total)
```

### Sample Output
```text
MST edges: [('A', 'B', 2), ('B', 'C', 1), ('B', 'D', 4)]
Total weight: 7
```

### Source Code File
[Download/open the Python source](36_prims_algorithm.py)

---

## Program 37: Krushkals Algorithm

### Objective
Find a minimum spanning tree using Kruskal's algorithm.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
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

### Sample Output
```text
MST edges: [('B', 'C', 1), ('A', 'B', 2), ('B', 'D', 4)]
Total weight: 7
```

### Source Code File
[Download/open the Python source](37_krushkals_algorithm.py)
## Program 38: Knapsack Problem

### Objective
Solve the 0/1 knapsack problem using dynamic programming.

### Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

### Python Program
```python
weights = [2, 3, 4, 5]
values = [3, 4, 5, 6]
capacity = int(input("Enter knapsack capacity: "))
n = len(weights)
dp = [[0] * (capacity + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    for w in range(capacity + 1):
        dp[i][w] = dp[i - 1][w]
        if weights[i - 1] <= w:
            dp[i][w] = max(
                dp[i][w],
                values[i - 1] + dp[i - 1][w - weights[i - 1]]
            )
print("Maximum value:", dp[n][capacity])
```

### Sample Output
```text
Enter knapsack capacity: 5
Maximum value: 7
```

### Source Code File
[Download/open the Python source](38_knapsack_problem.py)
