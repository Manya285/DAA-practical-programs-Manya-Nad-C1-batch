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

