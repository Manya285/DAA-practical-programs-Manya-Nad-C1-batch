"""Program 19: Selection Sort
Objective: Sort a list by repeatedly selecting the minimum remaining element.
"""

arr = list(map(int, input("Enter elements: ").split()))
for i in range(len(arr)):
    min_index = i
    for j in range(i + 1, len(arr)):
        if arr[j] < arr[min_index]:
            min_index = j
    arr[i], arr[min_index] = arr[min_index], arr[i]
print("Sorted list:", arr)
