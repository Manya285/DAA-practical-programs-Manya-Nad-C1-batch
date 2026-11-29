# Program 5: Fibonacci Series without Recursion

## Objective
Generate Fibonacci series using iteration.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
n = int(input("Enter number of terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()
```

## Sample Output
```text
Enter number of terms: 7
0 1 1 2 3 5 8
```

## Source Code File
[Download/open the Python source](../programs/05_fibonacci_without_recursion.py)
