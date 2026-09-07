# SWEA 4828 - min max

T = int(input())
for t in range(1, T+1) :
    n = int(input())
    num_list = list(map(int, input().split()))
    max_num = max(num_list)
    min_num = min(num_list)
    result = max_num - min_num
    print(f'#{t} {result}')