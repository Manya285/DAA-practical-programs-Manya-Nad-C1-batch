"""Program 14: Binary Search
Objective: Search for an element in a sorted list using binary search.
"""

arr = list(map(int, input("Enter sorted elements: ").split()))
key = int(input("Enter element to search: "))
low, high = 0, len(arr) - 1
found = -1
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == key:
        found = mid
        break
    elif arr[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
if found != -1:
    print("Element found at index", found)
else:
    print("Element not found")
