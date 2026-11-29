# Program 17: Quick Sort

## Objective
Sort a list using quick sort.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    smaller = [x for x in arr[:-1] if x <= pivot]
    greater = [x for x in arr[:-1] if x > pivot]
    return quick_sort(smaller) + [pivot] + quick_sort(greater)

arr = list(map(int, input("Enter elements: ").split()))
print("Sorted list:", quick_sort(arr))
```

## Sample Output
```text
Enter elements: 7 2 9 4 1
Sorted list: [1, 2, 4, 7, 9]
```

## Source Code File
[Download/open the Python source](../programs/17_quick_sort.py)
