# Function to perform DFS
def dfs(graph, start, visited=None, order=None):
    if visited is None:
        visited = set()
    if order is None:
        order = []

    visited.add(start)
    order.append(start)

    # Visit all neighbors
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited, order)

    return order


# ---- Main Program ----

# Input graph as adjacency list
graph = {}
n = int(input("Enter number of nodes: "))

print("Enter adjacency list (format: node: neighbor1 neighbor2 ... )")
for _ in range(n):
    line = input().split(":")
    node = line[0].strip()
    neighbors = line[1].strip().split()
    graph[node] = neighbors

source = input("Enter source node: ")

# Perform DFS
result = dfs(graph, source)

print("DFS Traversal Order:", result)