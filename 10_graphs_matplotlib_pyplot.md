# Program 10: Graphs using matplotlib and pyplot

## Objective
Plot a line graph using Matplotlib pyplot.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [1, 4, 9, 16, 25]
plt.plot(x, y, marker="o", label="y = x²")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.title("Simple Line Graph")
plt.legend()
plt.grid(True)
plt.show()
```

## Sample Output
```text
Output: A line graph of y = x² is displayed.
```

## Source Code File
[Download/open the Python source](../programs/10_graphs_matplotlib_pyplot.py)
