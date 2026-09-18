# SWEA 5105 - 미로의 거리

from collections import deque

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    field = []
    delta = [[0,1],[1,0],[0,-1],[-1,0]]
    l = 0
    visited = [[0]*n for _ in range(n)]
    result = 0

    for i in range(n) :
        line = list(map(int, input()))
        field.append(line)
        for j in range(n) :
            if line[j] == 3 :
                goal = [(i,j)]
            elif line[j] == 2 :
                start = [(i,j)]

    q = deque(start)

    while True :
        if q :
            now = q.popleft()
            i,j = now[0], now[1]
        else :
            break

        if field[i][j] == 3 :
            result = visited[i][j]
            break
        else :
            for k in range(4) :
                new_i = i + delta[k][0]
                new_j = j + delta[k][1]
                if (0 <= new_i < n) and (0 <= new_j < n) :
                    if field[new_i][new_j] != 1 :
                        if visited[new_i][new_j] == 0 :
                            counts = visited[i][j] + 1
                            visited[new_i][new_j] = counts
                            q.append((new_i,new_j))

    if result != 0 :
        result -= 1

    print("#{} {}".format(test_case, result))