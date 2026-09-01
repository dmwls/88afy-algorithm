# SWEA 4834 - 숫자 카드

T = int(input())

for test_case in range(1, T + 1):
    k = int(input())
    num = list(map(int, input()))
    count = [0]*10

    for i in range(k) :
        count[num[i]] += 1

    max_count = max(count)

    for i in range(9,0,-1) :
        if count[i] == max_count :
            max_num = i
            break

    print(f"#{test_case} {max_num} {max_count}")