# SWEA 1984 - 중간 평균값 구하기

T = int(input())

for test_case in range(1,T+1) :
    num_list = list(map(int, input().split()))
    n = len(num_list)

    for i in range(n) :
        for j in range(n-i-1):
            if num_list[j] > num_list[j+1] :
                num_list[j], num_list[j+1] = num_list[j+1], num_list[j]

    result = sum(num_list[1:n-1])/(n-2)

    print(f"#{test_case} {result:.0f}")