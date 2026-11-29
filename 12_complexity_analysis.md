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
[Download/open the Python source](../programs/12_complexity_analysis.py)
