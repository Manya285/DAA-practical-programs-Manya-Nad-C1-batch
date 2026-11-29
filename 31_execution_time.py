"""Program 31: Execution Time
Objective: Measure the execution time of a sample operation.
"""

import time

start = time.perf_counter()
total = 0
for i in range(1, 1_000_001):
    total += i
end = time.perf_counter()
print("Sum:", total)
print("Execution time:", end - start, "seconds")
