graph = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1],
    3: [4],
    4: [3],
    5: []
}

visited = set()


def dfs(node, component):
    visited.add(node)
    component.append(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, component)


components = []

for node in graph:
    if node not in visited:
        component = []
        dfs(node, component)
        components.append(component)

print("Connected Components:")

for component in components:
    print(component)

print("Total Components:", len(components))