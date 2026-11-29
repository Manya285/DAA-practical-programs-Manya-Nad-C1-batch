# Program 31: Execution Time

## Objective
Measure the execution time of a sample operation.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
import time

start = time.perf_counter()
total = 0
for i in range(1, 1_000_001):
    total += i
end = time.perf_counter()
print("Sum:", total)
print("Execution time:", end - start, "seconds")
```

## Sample Output
```text
Sum: 500000500000
Execution time: (depends on computer) seconds
```

## Source Code File
[Download/open the Python source](../programs/31_execution_time.py)
