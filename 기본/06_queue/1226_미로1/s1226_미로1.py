# SWEA 1226 - 미로1

from collections import deque

T = 10

for test_case in range(1,T+1) :
    test_num = int(input())
    field = []
    delta = [[0,1],[1,0],[0,-1],[-1,0]]
    visited = [[0]*16 for _ in range(16)]
    result = 0

    for i in range(16) :
        line = list(map(int, input()))
        field.append(line)
        for j in range(16) :
            if line[j] == 2 :
                start = (i,j)
            elif line[j] == 3 :
                goal = (i, j)

    q = deque([start])

    while True :
        if q :
            now = q.popleft()
            i, j = now[0], now[1]
        else :
            break

        if field[i][j] == 3:
            result = 1
            break
        else :
            for k in range(4) :
                new_i = i + delta[k][0]
                new_j = j + delta[k][1]
                if (0 <= new_i < 16) and (0 <= new_j < 16) :
                    if field[new_i][new_j] != 1 :
                        if visited[new_i][new_j] == 0 :
                            visited[new_i][new_j] = 1
                            q.append((new_i,new_j))

    print("#{} {}".format(test_num, result))