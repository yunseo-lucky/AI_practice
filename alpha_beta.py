def minimax(node, depth, alpha, beta, maximizingPlayer, values):
    # 리프(leaf) 노드면 값 반환
    if depth == 3:
        return values[node]

    if maximizingPlayer:
        maxEval = float('-inf')
        for i in range(2):  # 왼쪽, 오른쪽 자식
            eval = minimax(node * 2 + i, depth + 1, alpha, beta, False, values)
            maxEval = max(maxEval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:  # 가지치기 조건
                break
        return maxEval
    else:
        minEval = float('inf')
        for i in range(2):
            eval = minimax(node * 2 + i, depth + 1, alpha, beta, True, values)
            minEval = min(minEval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return minEval

# 리프 노드(말단 노드)의 값
values = [3, 5, 6, 9, 1, 2, 0, -1]

print("최적 해:", minimax(0, 0, float('-inf'), float('inf'), True, values))
