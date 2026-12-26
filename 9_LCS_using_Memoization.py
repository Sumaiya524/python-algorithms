counter = 0
memo= {} 
def lcsmemo(A, B, m, n):
    global counter
    global memo
    counter += 1
    if (m, n) in memo:
        return memo[(m,n)] # use already stored data if available
    if m == 0 or n == 0: # Base cases
        result = 0
    elif A[m-1] == B[n-1]:
        temp0 = memo[(m-1, n-1)] if (m-1, n-1) in memo else lcsmemo(A,B,m-1,n-1)
        result = 1 + temp0
    else:
        temp1 = memo[(m, n-1)] if (m, n-1) in memo else lcsmemo(A,B,m,n-1)
        temp2 = memo[(m-1, n)] if (m-1, n) in memo else lcsmemo(A,B,m-1,n)
        result = max(temp1 , temp2)
    memo[(m, n)] = result 
    return result


A = str(input("Enter 1st string: "))
B = str(input("Enter 2nd string: "))
m = len(A)
n = len(B)
LCSlength = lcsmemo(A, B, m, n)
print(f"Length of LCS is: {LCSlength}")
print("Total recursive call (memoization): ", counter)