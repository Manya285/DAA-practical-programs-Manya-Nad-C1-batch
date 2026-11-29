"""Program 9: Testing of Constraints
Objective: Validate input values against simple constraints.
"""

age = int(input("Enter age: "))
marks = float(input("Enter marks (0-100): "))
if age >= 18 and 0 <= marks <= 100:
    print("All constraints satisfied")
else:
    print("Constraint violation")
