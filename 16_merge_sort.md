# Program 16: Merge Sort

## Objective
Sort a list using the divide-and-conquer merge sort algorithm.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]

arr = list(map(int, input("Enter elements: ").split()))
print("Sorted list:", merge_sort(arr))
```

## Sample Output
```text
Enter elements: 8 3 5 1 9
Sorted list: [1, 3, 5, 8, 9]
```

## Source Code File
[Download/open the Python source](../programs/16_merge_sort.py)
