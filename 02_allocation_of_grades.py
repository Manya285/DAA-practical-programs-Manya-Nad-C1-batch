"""Program 2: Allocation of Grades
Objective: Allocate a grade according to the marks entered by the user.
"""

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
