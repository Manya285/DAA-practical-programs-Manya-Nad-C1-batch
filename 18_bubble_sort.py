"""Program 18: Bubble Sort
Objective: Sort a list by repeatedly swapping adjacent out-of-order elements.
"""

arr = list(map(int, input("Enter elements: ").split()))
n = len(arr)
for i in range(n):
    swapped = False
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            swapped = True
    if not swapped:
        break
print("Sorted list:", arr)
