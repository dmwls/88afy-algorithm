# SWEA 1966 - 숫자를 정렬하자# SWEA 1966 - 숫자를 정렬하자

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):
    n = int(input())
    num_list = list(map(int, input().split()))

    for i in range(len(num_list)-1, 0, -1) :
        for j in range(i) :
            if num_list[j] > num_list[j+1] :
                num_list[j], num_list[j+1] = num_list[j+1], num_list[j]

    result = " ".join(map(str, num_list))

    print(f"#{test_case} {result}")