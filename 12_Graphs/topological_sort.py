# Topological Sorting using DFS

graph = {
    0: [2, 3],
    1: [3, 4],
    2: [5],
    3: [5],
    4: [5],
    5: []
}


def topological_sort(graph):
    visited = set()
    stack = []

    def dfs(node):
        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)

        stack.append(node)

    for node in graph:
        if node not in visited:
            dfs(node)

    return stack[::-1]


result = topological_sort(graph)

print("Topological Sorting:")
print(result)