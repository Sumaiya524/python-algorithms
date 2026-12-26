counter = 0
def lcs_recursive(A, B, m, n):
    global counter
    counter += 1
    
    if m == 0 or n == 0:
        return 0
    if A[m - 1] == B[n - 1]:
        return 1 + lcs_recursive(A, B, m - 1, n - 1)
    else:
        temp1 = lcs_recursive(A, B, m, n - 1)
        temp2 = lcs_recursive(A, B, m - 1, n)
        return max(temp1,temp2)



A = str(input("Enter 1st string: "))
B = str(input("Enter 2nd string: "))
m = len(A)
n = len(B)
LCSlength = lcs_recursive(A, B, m, n)
print(f"Length of LCS is: {LCSlength}")
print("Total recursive call: ", counter)