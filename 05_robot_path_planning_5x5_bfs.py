from collections import deque

grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
]
start, goal = (0, 0), (4, 4)
q = deque([(start, [start])])
seen = {start}

while q:
    (r, c), path = q.popleft()
    if (r, c) == goal:
        print('Shortest path:', path)
        print('Moves:', len(path) - 1)
        break
    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 5 and 0 <= nc < 5 and grid[nr][nc] == 0 and (nr, nc) not in seen:
            seen.add((nr, nc))
            q.append(((nr, nc), path + [(nr, nc)]))
else:
    print('No path')
