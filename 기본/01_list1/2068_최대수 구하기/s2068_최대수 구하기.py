# SWEA 2068 - 최대수 구하기

T = int(input())

for test_case in range(1,T+1) :
    num_list = list(map(int, input().split()))
    n = len(num_list)

    for i in range(n) :
        for j in range(n-i-1) :
            if num_list[j] > num_list[j+1] :
                num_list[j], num_list[j+1] = num_list[j+1], num_list[j]

    print(f"#{test_case} {num_list[-1]}")