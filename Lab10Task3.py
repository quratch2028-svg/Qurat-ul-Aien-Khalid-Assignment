graph = {
    0: [1],
    1: [2],
    2: [0],
    3: []
}

# 0 = White (Unvisited)
# 1 = Grey (Processing)
# 2 = Black (Completed)

color = {node: 0 for node in graph}


def dfs(node):
    color[node] = 1

    for neighbor in graph[node]:

        if color[neighbor] == 1:
            return True

        if color[neighbor] == 0:
            if dfs(neighbor):
                return True

    color[node] = 2
    return False


def has_cycle():
    for node in graph:
        if color[node] == 0:
            if dfs(node):
                return True

    return False


if has_cycle():
    print("Cycle Detected")
else:
    print("No Cycle Detected")