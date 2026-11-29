# Program 1: Printing Table

## Objective
Print the multiplication table of a given number.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
```

## Sample Output
```text
Enter a number: 5
5 x 1 = 5
5 x 2 = 10
...
5 x 10 = 50
```

## Source Code File
[Download/open the Python source](../programs/01_printing_table.py)
