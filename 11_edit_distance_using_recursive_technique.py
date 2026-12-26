counter = 0
def editdistance(S, T, m, n):
    global counter
    counter += 1

    if m == 0:
        return n
    if n == 0:
        return m

    if S[m-1] == T[n-1]:
        return editdistance(S, T, m-1, n-1)

    else:
        insertion = editdistance(S, T, m, n-1) + 1
        deletion = editdistance(S, T, m-1, n) + 1
        replace = editdistance(S, T, m-1, n-1) + 1
        return min(insertion, deletion, replace)


S = input(str("Enter Source Text: "))
T = input(str("Enter Target Text: "))
m, n = len(S), len(T)
distance = editdistance(S, T, m, n)
print(f"Edit distance between '{S}' and '{T}': {distance}")
print("Total recursive call: ", counter)