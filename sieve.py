# Sieve of Eratosthenes: prints all primes up to n.

def sieve(n):
   num = [True]*(n+1)
   num[0]= False
   num[1]= False
   
   for i in range(2,n+1):
       if num[i]:
           for x in range(i*i,n+1,i):
               num[x] = False
   
   primes = []
   
   for y in range(2,n+1):
       if num[y]:
           primes.append(y)
   return primes         


n = int(input("Enter n: "))
if n<2:
    print(f"No primes up to {n}")
else:
    primes = sieve(n)

    print(f"Primes up to {n}:",end = " ")

    for x in primes:
      if not x == primes[-1]:
       print(x,end=", ") 
      else:
       print(x,end="")  
    print()   
    print(f"Count: {len(primes)}") 