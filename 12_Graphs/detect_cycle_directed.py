# Detect Cycle in Directed Graph

graph = {
    0: [1],
    1: [2],
    2: [3],
    3: [1]
}


def has_cycle(graph, node, visited, recursion_stack):

    visited.add(node)
    recursion_stack.add(node)

    for neighbor in graph[node]:

        if neighbor not in visited:
            if has_cycle(graph, neighbor, visited, recursion_stack):
                return True

        elif neighbor in recursion_stack:
            return True

    recursion_stack.remove(node)
    return False


visited = set()
recursion_stack = set()
cycle_found = False

for node in graph:
    if node not in visited:
        if has_cycle(graph, node, visited, recursion_stack):
            cycle_found = True
            break

if cycle_found:
    print("Cycle Detected in Directed Graph")
else:
    print("No Cycle Found in Directed Graph")