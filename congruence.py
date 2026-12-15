# This is a congruence toolkit

def gcd(a,b):
  if a==0 and b==0:
    print("Invalid")    
  else:
    a = abs(a)
    b = abs(b)
    if a<b:
       a,b = b,a    
    while(not b==0):
       a,b = b, a%b
  return a
     
def is_congruent(a,b,n):
    return (a-b)%n ==0  

def residue(a,n):
    return a%n 

def solve_linear(a, b, n):
    g = gcd(a, n)
    if b % g != 0:
        return []
    solutions = []
    for x in range(n):
        if (a * x - b) % n == 0:
            solutions.append(x)
    return solutions

    
print("1. Check a ≡ b (mod n)")
print("2. Find a mod n")
print("3. Solve ax ≡ b (mod n)")
c = input("Enter choice: ")

if c == "1" :
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    n = int(input("Enter n: "))
    if n <=0:
        print("n must be positive")
    else:
     if is_congruent(a,b,n):
        print(f"{a} ≡ {b} (mod {n}): Yes, since {a} - {b} = {a-b} = {(a-b)//n} x {n}")    
     else:
        print(f"{a} ≡ {b} (mod {n}): No, since {a} - {b} = {a-b} is not divisible by {n}")

elif c == "2" :
   a = int(input("Enter a: "))
   n = int(input("Enter n: "))
   if n <=0:
         print("n must be positive")
   else:
      r = residue(a,n)
      print(f"{a} mod {n} = {r}")
      print(f"Same class: ..., {r-2*n}, {r-n}, {r}, {r+n}, {r+2*n},...")

elif c == "3" :
   a = int(input("Enter a: "))
   b = int(input("Enter b: "))
   n = int(input("Enter n: "))
   if n<=0:
         print("n must be positive")
   else:
     p = solve_linear(a, b, n)
     r = gcd(a, n)
     if not p:
            print(f"{a}x ≡ {b} (mod {n}): gcd({a}, {n}) = {r}, no solutions (0 solutions)")
     else:
            print(f"{a}x ≡ {b} (mod {n}): gcd({a}, {n}) = {r}, solutions: ", end="")
            print(*p, sep=", ", end="")
            print(f" ({len(p)} solution/s)")
else:
    print("Invalid")         















     