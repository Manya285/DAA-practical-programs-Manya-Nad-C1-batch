# Program 6: Fibonacci Series with Recursion

## Objective
Generate Fibonacci numbers using a recursive function.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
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

## Sample Output
```text
Enter number of terms: 7
0 1 1 2 3 5 8
```

## Source Code File
[Download/open the Python source](../programs/06_fibonacci_with_recursion.py)
