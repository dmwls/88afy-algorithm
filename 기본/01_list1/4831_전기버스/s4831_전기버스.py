# SWEA 4831 - 전기버스

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):
    k, n, m = map(int, input().split())
    charger = list(map(int, input().split()))

    bus = 0
    counts = 0

    for i in range(m+1) :
        if (bus + k) >= n :
            bus = n
            break
        now = []
        for j in range(i, m) :
            if ((bus + k) >= charger[j]) & (bus < charger[j]) :
                now.append(charger[j])
            else :
                break
        if not now :
            continue
        else :
            bus = now[-1]
            counts += 1

    if bus != n :
        counts = 0
        
    print(f"#{test_case} {counts}")