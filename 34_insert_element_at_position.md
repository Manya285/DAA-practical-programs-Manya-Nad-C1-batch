# Program 34: Insert Element at Position

## Objective
Insert an element at a specified position in a list.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
value = int(input("Enter value to insert: "))
position = int(input("Enter position (0-based): "))
if 0 <= position <= len(arr):
    arr.insert(position, value)
    print("Updated list:", arr)
else:
    print("Invalid position")
```

## Sample Output
```text
Enter elements: 10 20 40
Enter value to insert: 30
Enter position (0-based): 2
Updated list: [10, 20, 30, 40]
```

## Source Code File
[Download/open the Python source](../programs/34_insert_element_at_position.py)
