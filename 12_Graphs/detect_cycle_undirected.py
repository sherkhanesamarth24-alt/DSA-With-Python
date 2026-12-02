# Detect Cycle in Undirected Graph

graph = {
    0: [1, 2],
    1: [0, 2, 3],
    2: [0, 1],
    3: [1]
}


def has_cycle(graph, node, visited, parent):

    visited.add(node)

    for neighbor in graph[node]:

        if neighbor not in visited:
            if has_cycle(graph, neighbor, visited, node):
                return True

        elif neighbor != parent:
            return True

    return False


visited = set()
cycle_found = False

for node in graph:
    if node not in visited:
        if has_cycle(graph, node, visited, -1):
            cycle_found = True
            break

if cycle_found:
    print("Cycle Detected in Graph")
else:
    print("No Cycle Found in Graph")