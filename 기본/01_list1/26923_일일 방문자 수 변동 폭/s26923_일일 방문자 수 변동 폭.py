# SWEA 26923 - 일일 방문자 수 변동 폭

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    a = list(map(int, input().split()))

    for i in range(n) :
        for j in range(n-i-1) :
            if a[j] > a[j+1] :
                a[j], a[j+1] = a[j+1], a[j]

    gap = a[-1] - a[0]

    print(f"#{test_case} {gap}")