# Program 33: Array Creation

## Objective
Create and display an array using Python's array module.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
from array import array

arr = array("i", [10, 20, 30, 40, 50])
print("Array:", arr)
print("First element:", arr[0])
print("Length:", len(arr))
```

## Sample Output
```text
Array: array('i', [10, 20, 30, 40, 50])
First element: 10
Length: 5
```

## Source Code File
[Download/open the Python source](../programs/33_array_creation.py)
