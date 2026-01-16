from collections import deque

# Function to perform BFS
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            order.append(node)

            # Add neighbors that are not visited
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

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

# Perform BFS
result = bfs(graph, source)

print("BFS Traversal Order:", result)