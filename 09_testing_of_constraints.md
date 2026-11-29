# Program 9: Testing of Constraints

## Objective
Validate input values against simple constraints.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
age = int(input("Enter age: "))
marks = float(input("Enter marks (0-100): "))
if age >= 18 and 0 <= marks <= 100:
    print("All constraints satisfied")
else:
    print("Constraint violation")
```

## Sample Output
```text
Enter age: 20
Enter marks (0-100): 78
All constraints satisfied
```

## Source Code File
[Download/open the Python source](../programs/09_testing_of_constraints.py)
