N = 8
board = [[0] * N for _ in range(N)]

def safe(r, c):
    for j in range(c):
        if board[r][j]:
            return False
    for dr in (-1, 1):
        i, j = r + dr, c - 1
        while 0 <= i < N and j >= 0:
            if board[i][j]:
                return False
            i += dr
            j -= 1
    return True

def solve(c):
    if c == N:
        return True
    for r in range(N):
        if safe(r, c):
            board[r][c] = 1
            if solve(c + 1):
                return True
            board[r][c] = 0
    return False

if solve(0):
    for row in board:
        print(' '.join('Q' if x else '.' for x in row))
else:
    print('No solution')
