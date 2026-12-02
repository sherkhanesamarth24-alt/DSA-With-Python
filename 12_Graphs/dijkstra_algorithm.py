# Dijkstra's Shortest Path Algorithm

import heapq

graph = {
    0: [(1, 4), (2, 1)],
    1: [(0, 4), (2, 2), (3, 5)],
    2: [(0, 1), (1, 2), (3, 8), (4, 10)],
    3: [(1, 5), (2, 8), (4, 2)],
    4: [(2, 10), (3, 2)]
}


def dijkstra(graph, start):

    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items() if isinstance(graph[current_node], dict) else graph[current_node]:

            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    return distances


start_node = 0

result = dijkstra(graph, start_node)

print("Shortest Distances from Node", start_node)

for node, distance in result.items():
    print(f"Node {node}: {distance}")