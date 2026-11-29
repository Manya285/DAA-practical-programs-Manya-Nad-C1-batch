"""Program 35: Delete element from Position
Objective: Delete an element from a specified position in a list.
"""

arr = list(map(int, input("Enter elements: ").split()))
position = int(input("Enter position (0-based): "))
if 0 <= position < len(arr):
    deleted = arr.pop(position)
    print("Deleted element:", deleted)
    print("Updated list:", arr)
else:
    print("Invalid position")
