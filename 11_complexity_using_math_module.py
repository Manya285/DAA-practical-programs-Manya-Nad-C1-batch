"""Program 11: Complexity using math module
Objective: Use the math module to calculate common growth values.
"""

import math

n = int(input("Enter a positive integer n: "))
if n <= 0:
    print("Please enter a positive integer")
else:
    print("log2(n):", math.log2(n))
    print("n log2(n):", n * math.log2(n))
    print("n squared:", n ** 2)
    print("2 to power n:", 2 ** n)
