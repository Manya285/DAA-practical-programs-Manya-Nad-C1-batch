# Program 7: Factorial of a Number without Recursion

## Objective
Calculate factorial using a loop.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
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

## Sample Output
```text
Enter a non-negative integer: 5
Factorial: 120
```

## Source Code File
[Download/open the Python source](../programs/07_factorial_without_recursion.py)
