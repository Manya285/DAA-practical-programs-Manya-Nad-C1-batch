# Program 19: Selection Sort

## Objective
Sort a list by repeatedly selecting the minimum remaining element.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
for i in range(len(arr)):
    min_index = i
    for j in range(i + 1, len(arr)):
        if arr[j] < arr[min_index]:
            min_index = j
    arr[i], arr[min_index] = arr[min_index], arr[i]
print("Sorted list:", arr)
```

## Sample Output
```text
Enter elements: 64 25 12 22 11
Sorted list: [11, 12, 22, 25, 64]
```

## Source Code File
[Download/open the Python source](../programs/19_selection_sort.py)
