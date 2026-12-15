import heapq

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def h(s):
    return sum(
        abs(i // 3 - (v - 1) // 3) + abs(i % 3 - (v - 1) % 3)
        for i, v in enumerate(s) if v
    )

pq = [(h(start), 0, start, [start])]
seen = set()

while pq:
    f, g, s, path = heapq.heappop(pq)
    if s in seen:
        continue
    seen.add(s)
    if s == goal:
        print('Moves:', g)
        for p in path:
            print(p[:3], p[3:6], p[6:])
        break
    z = s.index(0)
    r, c = divmod(z, 3)
    for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            a = list(s)
            j = nr * 3 + nc
            a[z], a[j] = a[j], a[z]
            a = tuple(a)
            if a not in seen:
                heapq.heappush(pq, (g + 1 + h(a), g + 1, a, path + [a]))
else:
    print('No solution')
