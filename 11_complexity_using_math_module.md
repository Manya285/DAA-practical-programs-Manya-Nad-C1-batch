# Program 11: Complexity using math module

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
[Download/open the Python source](../programs/11_complexity_using_math_module.py)
