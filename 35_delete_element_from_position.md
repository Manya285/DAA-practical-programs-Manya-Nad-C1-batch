# Program 35: Delete element from Position

## Objective
Delete an element from a specified position in a list.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
position = int(input("Enter position (0-based): "))
if 0 <= position < len(arr):
    deleted = arr.pop(position)
    print("Deleted element:", deleted)
    print("Updated list:", arr)
else:
    print("Invalid position")
```

## Sample Output
```text
Enter elements: 10 20 30 40
Enter position (0-based): 2
Deleted element: 30
Updated list: [10, 20, 40]
```

## Source Code File
[Download/open the Python source](../programs/35_delete_element_from_position.py)
