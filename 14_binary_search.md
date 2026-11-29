# Program 14: Binary Search

## Objective
Search for an element in a sorted list using binary search.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
arr = list(map(int, input("Enter sorted elements: ").split()))
key = int(input("Enter element to search: "))
low, high = 0, len(arr) - 1
found = -1
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == key:
        found = mid
        break
    elif arr[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
if found != -1:
    print("Element found at index", found)
else:
    print("Element not found")
```

## Sample Output
```text
Enter sorted elements: 10 20 30 40 50
Enter element to search: 40
Element found at index 3
```

## Source Code File
[Download/open the Python source](../programs/14_binary_search.py)
