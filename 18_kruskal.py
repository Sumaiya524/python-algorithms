def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

def union(x, y):
    a = find(x)
    b = find(y)

    if a != b:
        parent[b] = a
        return True
    return False

def kruskal(n, edges):
    global parent
    parent = list(range(n))
    edges.sort()

    mst = []
    for w, u, v in edges:
        if union(u, v):
            mst.append((w, u, v))

    return mst

# Main
v = 8
edges = [
    (20, 0, 3),
    (30, 0, 1),
    (30, 1, 2),
    (50, 3, 1),
    (10, 0, 4),
    (40, 0, 5),
    (30, 3, 4),
    (40, 3, 6),
    (20, 2, 4),
    (70, 2, 5),
    (10, 4, 7),
    (60, 4, 5),
    (50, 5, 7),
    (30, 6, 7)   
]

mst = kruskal(v, edges)

cost = 0
for w, u, v in mst:
    print(u, "to", v, "weight:", w)
    cost += w

print("Total cost:", cost)
