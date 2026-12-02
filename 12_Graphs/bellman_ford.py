# Bellman-Ford Algorithm

vertices = 5

edges = [
    (0, 1, 4),
    (0, 2, 5),
    (1, 2, -2),
    (1, 3, 6),
    (2, 3, 3),
    (3, 4, 2)
]


def bellman_ford(vertices, edges, start):

    distance = [float('inf')] * vertices
    distance[start] = 0

    # Relax all edges V-1 times
    for _ in range(vertices - 1):

        updated = False

        for u, v, weight in edges:

            if distance[u] != float('inf'):
                new_distance = distance[u] + weight

                if new_distance < distance[v]:
                    distance[v] = new_distance
                    updated = True

        if not updated:
            break

    # Check negative weight cycle
    for u, v, weight in edges:

        if distance[u] != float('inf'):
            if distance[u] + weight < distance[v]:
                print("Negative Weight Cycle Detected")
                return

    print("Shortest Distances:")

    for node in range(vertices):
        print(f"Node {node}: {distance[node]}")


bellman_ford(vertices, edges, 0)