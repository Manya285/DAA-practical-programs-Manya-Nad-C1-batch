# Program 8: Factorial using Recursion

## Objective
Calculate factorial using recursion.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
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

## Sample Output
```text
Enter a non-negative integer: 5
Factorial: 120
```

## Source Code File
[Download/open the Python source](../programs/08_factorial_with_recursion.py)
