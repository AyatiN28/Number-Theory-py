# This is a GCD Calculator

def gcd(a,b):
   
    if a==0 and b==0:
        print("Invalid")    
    else:
     t=a
     p=b
     a = abs(a)
     b = abs(b)
     if a<b:
         a,b = b,a 
     if t<0 or p<0:
         print(f"Using absolute values: gcd({abs(t)},{abs(p)})")    
     while(not b==0):
        print(f"{a} = {a//b} x {b} + {a%b}")
        a,b = b, a%b

     print(f"GCD of {t} and {p} is {a}")
        
print("This program is strictly for integers, for which gcd is defined.")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

gcd(a,b)

