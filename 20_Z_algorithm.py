text = input()
pattern = input()

combined = pattern + "#" + text
m = len(pattern)
n = len(combined)
z = [0] * n

def createZarray(combined):
    i, j, counter = 0, 1, 0
    left = j

    while j < n:
        if combined[i] == combined[j]:
            i += 1
            j += 1
            counter += 1

        if j == n or combined[i] != combined[j]:
            z[left] = counter
            i = 0
            j = left + 1
            counter = 0
            left = j

createZarray(combined)

found = False

for i in range(n):
    if z[i] == m:
        print("Pattern is found at", i - m - 1)
        found = True

if not found:
    print("Not found")

    