"""Program 33: Array Creation
Objective: Create and display an array using Python's array module.
"""

from array import array

arr = array("i", [10, 20, 30, 40, 50])
print("Array:", arr)
print("First element:", arr[0])
print("Length:", len(arr))
