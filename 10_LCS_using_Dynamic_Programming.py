import numpy as np

def lcs(A, B):
    m, n = len(A), len(B)
    t = np.zeros((m+1, n+1), int)

    for i in range(m):
        for j in range(n):
            t[i+1][j+1] = t[i][j]+1 if A[i]==B[j] else max(t[i][j+1], t[i+1][j])

    i, j = m, n
    s = []

    while i and j:
        if A[i-1] == B[j-1]:
            s.append(A[i-1]); i -= 1; j -= 1
        elif t[i-1][j] > t[i][j-1]:
            i -= 1
        else:
            j -= 1

    return t[m][n], ''.join(s[::-1])


A = input("Enter 1st String: ")
B = input("Enter 2nd String: ")

l, s = lcs(A, B)
print("Length of LCS:", l)
print("LCS:", s)

