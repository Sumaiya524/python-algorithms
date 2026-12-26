import numpy as np

def safe(r, c, n, board):
    for j in range(c):
        if board[r][j]:
            return False

    i, j = r-1, c-1
    while i >= 0 and j >= 0:
        if board[i][j]:
            return False
        i -= 1
        j -= 1

    i, j = r+1, c-1
    while i < n and j >= 0:
        if board[i][j]:
            return False
        i += 1
        j -= 1
    return True


def nQueens(c, n, board):
    if c == n:
        return True
    for r in range(n):
        if safe(r, c, n, board):
            board[r][c] = 1
            if nQueens(c+1, n, board):
                return True
            board[r][c] = 0
    return False


n = int(input("Enter number of queens: "))
board = np.zeros((n, n), dtype=int)
if nQueens(0, n, board):
    print("Solution:")
    for row in board:
        print(*row)
else:
    print("No solution exists")

