"""Program 7: Factorial of a Number without Recursion
Objective: Calculate factorial using a loop.
"""

n = int(input("Enter a non-negative integer: "))
if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print("Factorial:", fact)
