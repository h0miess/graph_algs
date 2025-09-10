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

ex = {
    'B': ['A', 'C'],
    'A': ['B', 'D'],
    'C': ['B', 'D'],
    'D': ['C', 'F', 'A', 'E'],
    'E': ['D', 'H'],
    'F': ['D', 'H'],
    'H': ['E', 'F']
}

def eil(d):

    visited = dict()
    for v in vertices:
        visited[v] = False

    if dfs(list(d.keys())[0], visited) != len(list(d.keys())):
        print("Граф не связный")
        return False
    
    for c in d.values():
        if len(c) % 2 != 0:
            print("Не эейлеров")
            return False

    return True    
        
def halfEil(d):
    visited = dict()
    for v in vertices:
        visited[v] = False

    if dfs(list(d.keys())[0], visited) != len(list(d.keys())):
        print("Граф не связный")
        return False
    
    count = 0
    for c in d.values():
        if len(c) % 2 != 0:
            count += 1
            if count > 2:
                print("Не полуэйлеров")
                return False
    
    return True

t, p = list(), list()
def eilCycle(v, inc):
    if len(inc[v]) != 0:
        cur = v
        next = inc[v][0]
        inc[v].remove(next)
        inc[next].remove(cur)
        t.append(cur)
        eilCycle(next, inc)
    else:
        p.append(v)
        if len(t) == 0:
            return p
        eilCycle(t.pop(), inc)
    return p 

def dfs(u, visited):
    visitedVertices = 1
    visited[u] = True
    for v in vertices:
        if not visited[v]:
            visitedVertices += dfs(v, visited)
    return visitedVertices


n = int(input("|V|="))
l = dict()
for i in range(n):
    c = list(input().split())
    val = c[1:]
    l[c[0]] = val
# l = ex
start = input("start from: ")
vertices = list(l.keys())

if eil(l):
    print("Эейлеров")
    print(eilCycle(vertices[0], l))
elif halfEil(l):
    print("Полуйэлеров")
    for i in l.items():
        if len(i[1]) % 2 != 0:
            print (eilCycle(i[0], l))
            break

