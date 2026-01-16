n=int (input("enter numbers of nodes:"))
nodes=[]
print("enter node names:")
for i in range(n):
    name=input(f"Node {} name:".format(i+1))
    nodes.append(name)

    graph={}
    print("enter adjacent nodes for each node(seperate by space):")
    for node in nodes:
        neighbors=input(f"Neighbors of {}:" format(node)).split()
        graph[node]=neighbors

    print("Adjacency list representation:")
    for node in graph:
        print(node,"->",",".join(graph[node]))

    start=input("enter starting node for BFS:")
    visited=[]
    queue=[]
    visited.append(start)
    queue.append(start)
    print("BFS traversal:",end="")
    while queue:
        node=queue.pop(0)
        print(node,end="")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)
    
