yyfrom collections import deque

# Read number of nodes
n = int(input("Enter number of nodes: "))

# Read adjacency list
adj = {}
for i in range(n):
    print(f"Enter neighbors of node {i} separated by space:")
    neighbors = list(map(int, input().split()))
    adj[i] = neighbors

# Read source node
src = int(input("Enter source node for BFS: "))

# BFS Implementation
visited = set()
queue = deque([src])
visited.add(src)

print("\nBFS Traversal Order:", end=" ")

while queue:
    node = queue.popleft()
    print(node, end=" ")

    for neighbor in adj[node]:
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append(neighbor)

print()
