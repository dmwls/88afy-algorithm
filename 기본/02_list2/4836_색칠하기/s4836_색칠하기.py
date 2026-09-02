# SWEA 4836 - 색칠하기

T = int(input())

for t in range(1, T+1) :
    list = [[0]*10 for _ in range(10)]
    n = int(input())
    for i in range(n) :
        r1, c1, r2, c2, color = map(int, input().split())
        for i in range(r1, r2+1) :
            for j in range(c1, c2+1) :
                list[i][j] += color
    count = 0
    for i in list :
        for j in i :
            if j == 3 :
                count += 1
    print(f'#{t} {count}')