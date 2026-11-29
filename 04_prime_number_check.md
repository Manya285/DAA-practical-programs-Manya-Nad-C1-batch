# Program 4: Prime Number Check

## Objective
Check whether a number is prime or not.

## Algorithm
1. Start the program.
2. Take the required input or define the sample data.
3. Apply the logic of the algorithm.
4. Display the result.
5. Stop.

## Python Program
```python
n = int(input("Enter a number: "))
if n <= 1:
    print("Not a Prime Number")
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")
```

## Sample Output
```text
Enter a number: 17
Prime Number
```

## Source Code File
[Download/open the Python source](../programs/04_prime_number_check.py)
