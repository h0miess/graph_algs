import copy

def b(graph):
    vertices = list(graph.keys())

    og = copy.deepcopy(graph)
    order = dfs(graph, None, vertices[0], list(), og)
    
    colored = dict()
    for v in vertices:
        colored[v] = None

    visited = list()
    for v in order:
        if v not in visited:
            visited += dfsColor(og, v, set(), order, order.index(v), colored, visited) 
    
    print(colored)
    for c in vertices:
        for l in graph[c]:
            if colored[c] != colored[l]:
                print(c + l)

def dfsColor(graph, node, visited, order, color, colored, restricted):
    if node in restricted:
        return
    colored[node] = color
    if node not in visited:
        visited.add(node)
        for neighbor in graph[node]:
            dfsColor(graph, neighbor, visited, order, color, colored, restricted)
    return visited

    

def dfs(graph, fr,  node, visited, og):
    if node not in visited:
        visited.append(node)
        if fr != None:
                og[fr].remove(node)
        for neighbor in graph[node]:
            # if neighbor in visited:
            #     og[neighbor].remove(node)
            dfs(graph, node,  neighbor, visited, og)
    
    return visited

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'C1'],
    'C': ['A', 'D'],
    'D': ['B', 'C'],
    'C1': ['B', 'D1', 'F'],
    'D1': ['C1', 'E'],
    'E': ['F', 'D1'],
    'F': ['H', 'I', 'C1', 'E'],
    'H': ['F'],
    'I': ['F']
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

b(inc1)
    