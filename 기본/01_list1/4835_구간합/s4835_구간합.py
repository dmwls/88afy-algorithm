# SWEA 4835 - 구간합

T = int(input())

for t in range(1, T+1) :
    n, m = map(int, input().split())
    list_num = list(map(int, input().split()))

    min_num = float('inf')
    max_num = 0

    for i in range(n - m + 1) :
        sum_num = 0
        for j in range(m) :
            sum_num += list_num[i+j]
        min_num = min(min_num, sum_num)
        max_num = max(max_num, sum_num)

    answer = max_num - min_num
    print(f'#{t} {answer}')