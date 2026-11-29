"""Program 12: Complexity Analysis
Objective: Demonstrate linear-time and quadratic-time operations by counting iterations.
"""

n = int(input("Enter n: "))
linear_count = 0
for i in range(n):
    linear_count += 1

quadratic_count = 0
for i in range(n):
    for j in range(n):
        quadratic_count += 1

print("Linear loop operations:", linear_count)
print("Nested loop operations:", quadratic_count)
