ex = {
    'A':  ['B'],
    'B': ['A', 'C', 'D'],
    'C': ['B'],
    'D': ['B', 'E', 'F', 'H'],
    'F': ['D'],
    'E': ['D'],
    'H': ['D', 'I'],
    'I': ['H']
}

def pruf(graph):
    vertices = list(graph.keys())

    leaves = list()
    for v in vertices:
        if len(graph[v]) == 1:
            leaves.append(v)

    ans = list()

    for _ in range(len(vertices) - 2):
        m = min(leaves)
        leaves.remove(m)
        neighbor = graph[m][0]
        ans.append(neighbor)
        graph[neighbor].remove(m)
        graph[m] = []
        
        if len(graph[neighbor]) == 1:
            leaves.append(neighbor)
    
    print(*ans)
    return ans

def decodePruf(vertices, prufList):
    ans = dict()
    last = prufList[-1]
    vertices.sort()
    for v in vertices:
            ans[v] = []

    while len(vertices) != 2:
        for v in vertices:
            if v not in prufList:
                vertices.remove(v)
                neighbor = prufList[0]
                ans[v].append(neighbor)
                prufList.remove(neighbor)
                ans[neighbor].append(v)
                break
    
    ans[vertices[-1]].append(last)
    ans[last].append(vertices[-1])

    print(ans)
    return ans


vec1 = {
    1: [2, 7],
    2: [1],
    3: [7],
    4: [5],
    5: [4, 6, 7, 8],
    6: [5, 11],
    7: [1, 3, 5],
    8: [5, 9],
    9: [8, 10],
    10: [9],
    11: [6]
}

pr = [2, 11, 2, 3, 3, 4, 5, 9, 5]
prv = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
# decodePruf(list(vec1.keys()), pruf(vec1))
pruf(vec1)
decodePruf(prv, pr)