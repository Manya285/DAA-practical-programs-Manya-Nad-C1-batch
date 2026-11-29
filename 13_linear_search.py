"""Program 13: Linear Search
Objective: Search for an element by checking each list item.
"""

arr = list(map(int, input("Enter elements: ").split()))
key = int(input("Enter element to search: "))
for i, value in enumerate(arr):
    if value == key:
        print("Element found at index", i)
        break
else:
    print("Element not found")
