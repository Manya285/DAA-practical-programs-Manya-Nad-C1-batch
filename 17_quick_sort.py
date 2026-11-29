"""Program 17: Quick Sort
Objective: Sort a list using quick sort.
"""

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    smaller = [x for x in arr[:-1] if x <= pivot]
    greater = [x for x in arr[:-1] if x > pivot]
    return quick_sort(smaller) + [pivot] + quick_sort(greater)

arr = list(map(int, input("Enter elements: ").split()))
print("Sorted list:", quick_sort(arr))
