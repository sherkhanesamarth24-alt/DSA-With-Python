# Floyd-Warshall Algorithm

INF = float('inf')

# Adjacency Matrix
graph = [
    [0,   5,   INF, 10],
    [INF, 0,   3,   INF],
    [INF, INF, 0,   1],
    [INF, INF, INF, 0]
]


def floyd_warshall(graph):

    vertices = len(graph)

    distance = [row[:] for row in graph]

    for k in range(vertices):
        for i in range(vertices):
            for j in range(vertices):

                if distance[i][k] + distance[k][j] < distance[i][j]:

                    distance[i][j] = (
                        distance[i][k] + distance[k][j]
                    )

    return distance


result = floyd_warshall(graph)

print("All Pairs Shortest Distance:")

for row in result:
    print(row)