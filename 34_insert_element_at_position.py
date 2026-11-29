"""Program 34: Insert Element at Position
Objective: Insert an element at a specified position in a list.
"""

arr = list(map(int, input("Enter elements: ").split()))
value = int(input("Enter value to insert: "))
position = int(input("Enter position (0-based): "))
if 0 <= position <= len(arr):
    arr.insert(position, value)
    print("Updated list:", arr)
else:
    print("Invalid position")
