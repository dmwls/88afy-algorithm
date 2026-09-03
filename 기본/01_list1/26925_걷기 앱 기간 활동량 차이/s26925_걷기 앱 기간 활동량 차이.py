# SWEA 26925 - 걷기 앱 기간 활동량 차이

T = int(input())

for test_case in range(1,T+1) :
    n, m = map(int, input().split())
    walk = list(map(int, input().split()))

    min_num = float("inf")
    max_num = 0

    for i in range(n-m+1) :
        temp = 0
        for j in range(m) :
            temp += walk[i+j]
        if temp > max_num :
            max_num = temp
        if temp < min_num :
            min_num = temp

    gap = max_num - min_num

    print(f"#{test_case} {gap}")