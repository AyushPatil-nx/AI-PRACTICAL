values = [3, 5, 6, 9, 1, 2, 0, -1]

def ab(depth, idx, is_max, alpha, beta):
    if depth == 3:
        return values[idx]
    if is_max:
        best = float('-inf')
        for i in range(2):
            v = ab(depth + 1, idx * 2 + i, False, alpha, beta)
            best = max(best, v)
            alpha = max(alpha, best)
            if alpha >= beta:
                break
        return best
    else:
        best = float('inf')
        for i in range(2):
            v = ab(depth + 1, idx * 2 + i, True, alpha, beta)
            best = min(best, v)
            beta = min(beta, best)
            if alpha >= beta:
                break
        return best

print('Optimal value:', ab(0, 0, True, float('-inf'), float('inf')))
