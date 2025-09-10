def find_bridges(graph):
    time = 0
    visited = set()
    parent = {}
    low = {}
    disc = {}
    bridges = []

    def dfs(node):
        nonlocal time
        visited.add(node)
        time += 1
        low[node] = time
        disc[node] = time

        for neighbor in graph[node]:
            if neighbor not in visited:
                parent[neighbor] = node
                dfs(neighbor)
                low[node] = min(low[node], low[neighbor])

                if low[neighbor] > disc[node]:
                    bridges.append((node, neighbor))
            elif neighbor != parent[node]:
                low[node] = min(low[node], disc[neighbor])

    for node in graph:
        if node not in visited:
            parent[node] = None
            dfs(node)

    return bridges

# Применяем алгоритм к предоставленному графу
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

result = find_bridges(graph)
print("Bridges in the graph:")
print(result)