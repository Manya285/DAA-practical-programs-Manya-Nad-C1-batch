# Program 38: Knapsack Problem

## Objective
Solve the 0/1 knapsack problem using dynamic programming.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
weights = [2, 3, 4, 5]
values = [3, 4, 5, 6]
capacity = int(input("Enter knapsack capacity: "))
n = len(weights)
dp = [[0] * (capacity + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    for w in range(capacity + 1):
        dp[i][w] = dp[i - 1][w]
        if weights[i - 1] <= w:
            dp[i][w] = max(
                dp[i][w],
                values[i - 1] + dp[i - 1][w - weights[i - 1]]
            )
print("Maximum value:", dp[n][capacity])
```

## Sample Output
```text
Enter knapsack capacity: 5
Maximum value: 7
```

## Source Code File
[Download/open the Python source](../programs/38_knapsack_problem.py)
