# Program 32: Memory Used

## Objective
Estimate Python memory allocation for a sample operation using tracemalloc.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
import tracemalloc

tracemalloc.start()
numbers = [i for i in range(10000)]
current, peak = tracemalloc.get_traced_memory()
print("Current memory:", current, "bytes")
print("Peak memory:", peak, "bytes")
tracemalloc.stop()
```

## Sample Output
```text
Current memory: (depends on Python runtime) bytes
Peak memory: (depends on Python runtime) bytes
```

## Source Code File
[Download/open the Python source](../programs/32_memory_used.py)
