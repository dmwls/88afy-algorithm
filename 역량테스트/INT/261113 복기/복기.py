T = int(input())

for test_case in range(1,T + 1) :
    n, k = map(int, input().split())
    n_list = list(map(int, input().split()))
    k_list = list(map(int, input().split()))

    i, j = 0, 0
    check = 0

    while (0 <= i < k) and (0 <= j < n):
        if k_list[i] == n_list[j]:
            check += 1
            i += 1
            j += 1
        else :
            j += 1

    if check == k :
        answer = 1
    else :
        answer = 0

    print(f'#{test_case} {answer}')