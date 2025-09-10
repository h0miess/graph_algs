def gam(graph):
    vertices = list(graph.keys())
    n = len(vertices)
    for v in vertices:
        if len(graph[v]) < n / 2:
            print("Не гамильтонов по первой")
            return
    print("Гамильтонов по первой")

def gam2(graph):
    verticies = list(graph.keys())
    n = len(verticies)

    for v in verticies:
        for u in verticies[1:]:
            if u not in graph[v]:
                if len(graph[u]) + len(graph[u]) < n:
                    print("Не гамильтонов по второй")
                    return
    print("Гамильтонов по второй")


def g(graph):
    vertices = list(graph.keys())

    c = 0
    stop = 0
    while True:
        if vertices[0] in graph[vertices[1]]:
            first = vertices[0]
            vertices.remove(first)
            vertices.append(first)
            c += 1
        else:
            for u in vertices[2:]:
                if u in graph[vertices[0]]:
                    sec = u
                    secInd = vertices.index(sec)
                    break
            vertices = vertices[:1] + vertices[1:secInd + 1][::-1] + vertices[secInd + 1:]
            c = 0
            continue

        stop += 1
        if c == len(vertices):
            break
        elif stop > len(vertices)**3:
            print("Нет гамильтонова пути и цикла")
            return []
        return vertices

ex = {
    'E': ['D', 'B', 'F'],
    'A': ['B', 'C', 'D'],
    'F': ['E', 'D', 'C'],
    'B': ['A', 'E', 'C'],
    'D': ['A', 'E', 'F'],
    'C': ['A', 'B', 'F'],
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

gam(inc1)
gam2(inc1)
print(g(inc1))
    