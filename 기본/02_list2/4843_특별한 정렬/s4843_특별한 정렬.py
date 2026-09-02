# SWEA 4843 - 특별한 정렬

T = int(input())

for test_case in range(1, T+1) :
    n = int(input())
    num_list = list(map(int, input().split()))

    result = []

    while num_list :
        max_num = max(num_list)
        min_num = min(num_list)
        result.append(max_num)
        result.append(min_num)
        num_list.remove(max_num)
        num_list.remove(min_num)


    
    print(f'#{test_case}', end = "")
    for i in range(10) :
        print(f" {result[i]}", end = "")
    print()