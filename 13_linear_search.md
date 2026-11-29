# Program 13: Linear Search

## Objective
Search for an element by checking each list item.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
arr = list(map(int, input("Enter elements: ").split()))
key = int(input("Enter element to search: "))
for i, value in enumerate(arr):
    if value == key:
        print("Element found at index", i)
        break
else:
    print("Element not found")
```

## Sample Output
```text
Enter elements: 10 20 30 40
Enter element to search: 30
Element found at index 2
```

## Source Code File
[Download/open the Python source](../programs/13_linear_search.py)
