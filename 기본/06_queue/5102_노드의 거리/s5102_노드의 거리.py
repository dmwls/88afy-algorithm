# SWEA 5102 - 노드의 거리

from collections import deque

def bfs(start, goal) :
    q = deque([(start, 0)])

    while q :
        n, cnt = q.popleft()

        if not visited[n] :
            visited[n] = 1

        for j in node[n] :
            if not visited[j] and j == goal :
                return cnt + 1
            elif not visited[j] :
                q.append((j, cnt + 1))

    return 0

T = int(input())

for test_case in range(1,T+1) :
    v, e = map(int, input().split())
    node = [[] for _ in range(v + 1)]
    visited = [0] * (v + 1)
    result = 0

    for i in range(e) :
        node1, node2 = map(int, input().split())
        node[node1].append(node2)
        node[node2].append(node1)

    start_node, goal_node = map(int, input().split())
    result = bfs(start_node, goal_node)

    print("#{} {}".format(test_case, result))