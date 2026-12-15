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

 ## Sieve of Eratosthenes (`sieve.py`)

Finds all primes up to n using the Sieve of Eratosthenes. The `sieve(n)` function returns the list of primes, and the program prints them with a count.

### How to run

```
python sieve.py
```

### Sample run

```
Enter n: 30
Primes up to 30: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29
Count: 10
```

### Notes and limitations

- Works for any integer. For n < 2, it prints that there are no primes.
- Accepts whole numbers only. Non-integer input will raise an error.
- Uses a list of size n + 1, so very large values of n (hundreds of millions or more) need a lot of memory.

## Congruence Toolkit (`congruence.py`)

A small menu-driven program for working with congruences. It can check whether a ≡ b (mod n), find a mod n along with its residue class, and solve linear congruences ax ≡ b (mod n) by trying every residue.

### How to run

```
python congruence_toolkit.py
```

### Sample run

```
1. Check a ≡ b (mod n)
2. Find a mod n
3. Solve ax ≡ b (mod n)
Enter choice: 3
Enter a: 3
Enter b: 6
Enter n: 9
3x ≡ 6 (mod 9): gcd(3, 9) = 3, solutions: 2, 5, 8 (3 solution/s)
```

### Notes and limitations

- n must be a positive integer.
- Solutions to ax ≡ b (mod n) are listed modulo n, one per residue class. There are gcd(a, n) of them if gcd(a, n) divides b, and none otherwise.
- Option 3 uses brute force, so it is slow for very large n.
- Accepts whole numbers only. Non-integer input will raise an error.
