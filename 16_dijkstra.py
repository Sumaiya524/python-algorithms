# Dijkstra Shortest path from a single source
import sys 

def dijkstra(graph, source): 
    N = len(graph) # Number of vertices
    
    print("Noden=", N) 
    values = [sys.maxsize] * N # Initialize all keys as infinite
    values[source] = 0 # initialize source 0
    included = [False] * N # To track vertices
    
    for _ in range(N): 
        u = min((values[i], i) for i in range(N) if not included[i])[1] 
        
        # Pick min key vertex
        included[u] = True # Include u
        
        # Update key and parent for neighbors of u
        for v in range(N): 
            if graph[u][v] != 0 and not included[v] and graph[u][v] + values[u] < values[v]: 
                values[v] = graph[u][v] + values[u] 
         
    for i in range(N): # Print the distances
        print(f"Distance from node {source} to {i} \t distance: {values[i]}") 

#############################################################################
# undirected graph
graph = [ 
    [0, 2, 0, 6, 0], 
    [2, 0, 3, 8, 5], 
    [0, 3, 0, 0, 7], 
    [6, 8, 0, 0, 9], 
    [0, 5, 7, 9, 0] 
] 

source = 2
dijkstra(graph, source)
