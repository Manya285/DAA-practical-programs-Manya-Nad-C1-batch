# Program 2: Allocation of Grades

## Objective
Allocate a grade according to the marks entered by the user.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
marks = float(input("Enter marks (0-100): "))
if not 0 <= marks <= 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
else:
    print("Grade: F")
```

## Sample Output
```text
Enter marks (0-100): 86
Grade: B
```

## Source Code File
[Download/open the Python source](../programs/02_allocation_of_grades.py)
