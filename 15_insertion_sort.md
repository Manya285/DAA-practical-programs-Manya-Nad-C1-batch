# Program 15: Insertion Sort

## Objective
Sort a list using insertion sort.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print("Sorted list:", arr)
```

## Sample Output
```text
Enter elements: 5 2 4 1 3
Sorted list: [1, 2, 3, 4, 5]
```

## Source Code File
[Download/open the Python source](../programs/15_insertion_sort.py)
