#integer multiplication Karatsuva
import math
counter = 0
def intmulkaratsuva(x,y, n):
    global counter
    counter += 1
    # base step
    if n==1:
        return x*y
    if n%2 == 0:
        m = n//2
    else:
        m = (n+1)//2
    powm = pow(10,m)
    pow2m = pow(10, 2*m)
    a = x // powm
    b = x % powm
    c = y // powm
    d = y % powm
    ac = intmulkaratsuva(a,c,m)
    f = intmulkaratsuva(a-b, c-d , m) ##### find (a-b)*(c-d)
    bd = intmulkaratsuva(b,d,m)
    result = pow2m * ac + powm * (ac + bd - f) + bd
    return result



x = int(input("Enter the first number: "))
y = int(input("Enter the second number: "))
n1 = int(math.log10(x)) + 1               # number of digit of x
n2 = int(math.log10(y)) + 1               # number of digit of y
n = min(n1, n2)
answer = intmulkaratsuva(x, y, n)
print("Multiplication result: ", answer)
print("Total recursive call (Karatsuva): ", counter)