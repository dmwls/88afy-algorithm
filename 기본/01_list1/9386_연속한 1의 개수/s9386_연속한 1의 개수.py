# SWEA 9386 - 연속한 1의 개수

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):
    n = int(input())
    num_list = list(map(int, input()))
    counts = []
    c = 0

    for i in num_list :
        if i == 1:
            c += 1
        else :
            c = 0
        if c != 0 :
            counts.append(c)

    result = max(counts)

    print(f"#{test_case} {result}")