counter = 0
memo = {}

def editmemo(A, B, m, n):

    global counter
    global memo

    counter += 1

    if (m, n) in memo:
        return memo[(m, n)]

    if m == 0:
        result = n

    elif n == 0:
        result = m

    elif A[m-1] == B[n-1]:
        temp0 = memo[(m-1, n-1)] if (m-1, n-1) in memo else editmemo(A,B,m-1,n-1)
        result = temp0

    else:
        temp1 = memo[(m, n-1)] if (m, n-1) in memo else editmemo(A,B,m,n-1)
        temp2 = memo[(m-1, n)] if (m-1, n) in memo else editmemo(A,B,m-1,n)
        temp3 = memo[(m-1, n-1)] if (m-1, n-1) in memo else editmemo(A,B,m-1,n-1)

        result = 1 + min(temp1, temp2, temp3)

    memo[(m, n)] = result
    return result


A = str(input("Enter 1st string: "))
B = str(input("Enter 2nd string: "))

m = len(A)
n = len(B)

distance = editmemo(A, B, m, n)

print(f"Edit Distance is: {distance}")
print("Total recursive call (memoization): ", counter)