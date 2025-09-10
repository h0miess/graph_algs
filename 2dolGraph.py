def dol(graph):
    colors = dict()

    for v in list(graph.keys()):
        colors[v] = True

    for v in list(graph.keys()):
        for u in graph[v]:
            colors[u] = not colors[v]
    
    for v in list(graph.keys()):
        for u in graph[v]:
            if colors[v] == colors[u]:
                print(colors)
                print("Не двудольный")
                return False
    
    print("Двудольный")
    print(colors)
    return True

ex = {
    'A': ['B'],
    'B': ['A', 'C'],
    'C': ['B', 'D'],
    'D': ['C', 'E'],
    'E': ['D']
}

inc1 = {
    'B': ['A'],
    'A': ['B', 'D'],
    'D': ['A', 'H', 'E', 'G'],
    'G': ['D', 'C'],
    'C': ['G', 'H'],
    'H': ['C', 'D', 'I', 'L'],
    'L': ['H', 'K'],
    'K': ['I', 'L'],
    'I': ['K', 'H', 'E', 'J'],
    'J': ['I', 'E', 'F'],
    'F': ['J', 'E'],
    'E': ['F', 'J', 'I', 'D']
}

dol(inc1)

