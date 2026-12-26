import numpy as np

def editDistance(A, B):
    m, n = len(A), len(B)
    t = np.zeros((m+1, n+1), int)

    for i in range(m+1):
        for j in range(n+1):
            if i == 0:
                t[i][j] = j
            elif j == 0:
                t[i][j] = i
            elif A[i-1] == B[j-1]:
                t[i][j] = t[i-1][j-1]
            else:
                t[i][j] = min(t[i][j-1], t[i-1][j], t[i-1][j-1]) + 1

    return t[m][n]


A = input("Enter 1st String: ")
B = input("Enter 2nd String: ")

print("Edit Distance:", editDistance(A, B))