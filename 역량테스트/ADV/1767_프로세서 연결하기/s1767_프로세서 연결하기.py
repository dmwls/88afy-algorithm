# SWEA 1767 - 프로세서 연결하기

def dfs():
    def backtrack(cost, num_pro,i):
        global nc, xp

        if i == len(pro) :
            if num_pro > xp :
                nc = cost
                xp = num_pro
            elif num_pro == xp :
                if cost < nc :
                    nc = cost
            return

        for j in range(5):
            if j != 4:
                new_pro_i, new_pro_j = pro[i]
                route = []
                go = True
                while (0 < new_pro_i < n-1) and (0 < new_pro_j < n-1):
                    new_pro_i += delta[j][0]
                    new_pro_j += delta[j][1]
                    if visited[new_pro_i][new_pro_j] == False and grid[new_pro_i][new_pro_j] == 0 :
                        route.append((new_pro_i, new_pro_j))
                    else :
                        go = False
                        break
                if go == True :
                    for a,b in route:
                        visited[a][b] = True

                    backtrack(cost + len(route), num_pro + 1,i+1)

                    for a,b in route:
                        visited[a][b] = False
            else:
                backtrack(cost, num_pro, i + 1)

    backtrack(0,0,0)
    return nc


T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    grid = []
    pro = []
    delta = [[0,1],[1,0],[0,-1],[-1,0]]
    counts = 0
    nc = float('inf')  # 최소 비용
    xp = 0  # 최대 프로세서

    for i in range(n):
        line = list(map(int, input().split()))
        for j in range(n):
            if line[j] == 1:
                if (i == 0) or (i == n-1) or (j == 0) or (j == n-1):
                    counts += 1
                else :
                    pro.append((i,j))
        grid.append(line)


    visited = [[False]*n for _ in range(n)]

    answer = dfs()

    if answer == float('inf') :
        answer = 0

    print(f"#{test_case} {answer}")