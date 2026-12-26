import sys 
def prim_mst(graph, root): 
    N = len(graph) # Number of vertices
    values = [sys.maxsize] * N # Initialize all distance values as infinite
    parent = [-1] * N # Array to store constructed MST
    values[root] = 0 # initialize values of root = 0
    included = [False] * N # To track vertices included in MST
    
    for _ in range(N): 
        # select index of minimum not visited values as current node u 
        u = min((values[i], i) for i in range(N) if not included[i])[1] 
        included[u] = True # Include u in MST, not to consider next
        
        # Update distances of neighbours of u
        for v in range(N): 
            if graph[u][v] != 0 and not included[v] and graph[u][v] < values[v]: 
                values[v] = graph[u][v] 
                parent[v] = u # set u as new parent of v, as relaxation done
    
    # output: printout MST
    print("MST using prim's technique:") 
    cost = 0
    
    # Print the constructed MST
    for i in range(N): 
        if i != root: 
            print(f"Edge {parent[i]} -> {i} \t weight: {values[i]}") 
            cost = cost + values[i] 
        else: 
            print(f"MST root node = {i}") 
            
    print("Total cost of MST: ", cost) 

#############################################################################
# undirected graph
graph = [ 
    [0, 2, 0, 6, 0], 
    [2, 0, 3, 8, 5], 
    [0, 3, 0, 0, 7], 
    [6, 8, 0, 0, 9], 
    [0, 5, 7, 9, 0] 
] 

root = 3
prim_mst(graph, root)
