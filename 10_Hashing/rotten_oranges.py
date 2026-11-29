# DSA - Queue Program 12: Rotten Oranges

from collections import deque

grid = [
    [2, 1, 1],
    [1, 1, 0],
    [0, 1, 1]
]

rows = len(grid)
cols = len(grid[0])

queue = deque()
fresh = 0

# Step 1: Add all rotten oranges to queue
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 2:
            queue.append((r, c, 0))
        elif grid[r][c] == 1:
            fresh += 1

# Directions: up, down, left, right
directions = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

minutes = 0

# Step 2: BFS
while queue:
    r, c, time = queue.popleft()
    minutes = max(minutes, time)

    for dr, dc in directions:
        nr = r + dr
        nc = c + dc

        if (0 <= nr < rows and
            0 <= nc < cols and
            grid[nr][nc] == 1):

            grid[nr][nc] = 2
            fresh -= 1
            queue.append((nr, nc, time + 1))

# Step 3: Result
if fresh == 0:
    print("Minimum Time:", minutes)
else:
    print("Minimum Time: -1")