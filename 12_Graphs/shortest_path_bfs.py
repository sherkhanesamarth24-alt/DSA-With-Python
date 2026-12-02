# Shortest Path in Unweighted Graph

from collections import deque

graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1, 6],
    4: [1, 6],
    5: [2, 6],
    6: [3, 4, 5]
}


def shortest_path(graph, start, destination):

    queue = deque([start])
    visited = {start}

    parent = {start: None}

    while queue:
        node = queue.popleft()

        if node == destination:
            break

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                queue.append(neighbor)

    # Check destination
    if destination not in parent:
        return None

    # Build shortest path
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()
    return path


start = 0
destination = 6

path = shortest_path(graph, start, destination)

if path:
    print("Shortest Path:", path)
    print("Distance:", len(path) - 1)
else:
    print("Path Not Found")