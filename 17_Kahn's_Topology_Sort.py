from collections import deque

def kahn(n, edges):
    adj = [[] for i in range(n)]
    indegree = [0] * n

    for u, v in edges:
        adj[u].append(v)
        indegree[v] += 1

    q = deque(i for i in range(n) if indegree[i] == 0)
    result = []

    while q:
        u = q.popleft()
        result.append(u)

        for v in adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)

    if len(result) == n:
        return result
    return "Invalid Graph"

########################################### Main
n = 8
edges = [ (0,1), (0,3), (1,5), (1,2), (3,2), (2,4), (5,2), (5,4), (7,3), (7,2), (7,4), (6,4), (6,5) ]

print("After Topological Sorting")
print(kahn(n, edges))
