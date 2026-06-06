graph=dict()
graph['A']=['B','D']
graph['B']=['A','D','C']
graph['C']=['B','D','E']
graph['D']=['A','B','C','E']
graph['E']=['C','D']


#adjacency list represent
# vertices=graph.keys()
# for v in vertices:
#     print(graph[v])


#adjacency matrix representation    
# matrix=graph.keys()
# rows=len(matrix)
# col=len(matrix)

edges=[]
for key in graph.keys():
    for adjacent in graph[key]:
        edges.append((key,adjacent))
print(edges)



    