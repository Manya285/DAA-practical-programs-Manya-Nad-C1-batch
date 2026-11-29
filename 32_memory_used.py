"""Program 32: Memory Used
Objective: Estimate Python memory allocation for a sample operation using tracemalloc.
"""

import tracemalloc

tracemalloc.start()
numbers = [i for i in range(10000)]
current, peak = tracemalloc.get_traced_memory()
print("Current memory:", current, "bytes")
print("Peak memory:", peak, "bytes")
tracemalloc.stop()
