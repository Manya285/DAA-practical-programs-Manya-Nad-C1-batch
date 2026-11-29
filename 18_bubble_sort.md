# Program 18: Bubble Sort

## Objective
Sort a list by repeatedly swapping adjacent out-of-order elements.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
n = len(arr)
for i in range(n):
    swapped = False
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            swapped = True
    if not swapped:
        break
print("Sorted list:", arr)
```

## Sample Output
```text
Enter elements: 5 1 4 2 8
Sorted list: [1, 2, 4, 5, 8]
```

## Source Code File
[Download/open the Python source](../programs/18_bubble_sort.py)
