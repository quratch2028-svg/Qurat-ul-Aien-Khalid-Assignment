# Graph Representation

vertices = 5

edges = [(0, 1), (0, 2),
         (1, 3), (2, 4)]

# Adjacency List
adj_list = [[] for i in range(vertices)]

# Adjacency Matrix
matrix = [[0] * vertices
          for i in range(vertices)]

for u, v in edges:
    adj_list[u].append(v)
    adj_list[v].append(u)

    matrix[u][v] = 1
    matrix[v][u] = 1

print("Adjacency List:")

for i in range(vertices):
    print(i, ":", adj_list[i])

print("\nAdjacency Matrix:")

for row in matrix:
    print(row)

print("\nMatrix Cells:", vertices * vertices)
print("List Entries:", sum(len(row)
                          for row in adj_list))