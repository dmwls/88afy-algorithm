# SWEA 2001 - 파리퇴치

T = int(input())

for t in range(1, T+1) :
    n, m = map(int, input().split())
    field = []
    for _ in range(n) :
        line = list(map(int, input().split()))
        field.append(line)
    result = 0
    for i in range(n-m+1) :
        for j in range(n-m+1) :
            counts = 0
            for k in range(m) :
                for l in range(m) :
                       counts += field[i+k][j+l]
            result = max(counts, result)
    print(f'#{t} {result}')
                