# Number-Theory-py

Number theory programs in Python.

## GCD Calculator (`gcd.py`)

Finds the greatest common divisor of two integers using Euclid's algorithm and prints each division step.

### How to run

```
python gcd.py
```

### Sample run

```
This program is strictly for integers, for which gcd is defined.
Enter first number: -48
Enter second number: 18
Using absolute values: gcd(48,18)
48 = 2 x 18 + 12
18 = 1 x 12 + 6
12 = 2 x 6 + 0
GCD of -48 and 18 is 6
```

### Notes and limitations

- Works for any integers: positive, negative, or zero.
- gcd(0, 0) is not defined, so the program prints "Invalid".
- Accepts whole numbers only. Non-integer input will raise an error.
