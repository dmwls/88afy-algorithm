# SWEA 26945 - 새로운 버스 노선

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    reservation = []
    r_s_1 = [None]*n # sort 1
    r_c = [0]*25 # count

    for _ in range(n):
        line = list(map(int, input().split()))
        reservation.append(line)
        r_c[line[1]] += 1

    for i in range(1,25) :
        r_c[i] += r_c[i-1]

    for i in reservation:
        r_s_1[r_c[i[1]]-1] = i
        r_c[i[1]] -= 1

    for j in range(n-1,0,-1):
        for i in range(j):
            if r_s_1[i][1] == r_s_1[i+1][1]:
                if r_s_1[i][1] > r_s_1[i+1][1]:
                    r_s_1[i], r_s_1[i+1] = r_s_1[i+1], r_s_1[i]

    counts = 0
    last = 0

    for i in range(n):
        if r_s_1[i][0] >= last :
            last = r_s_1[i][1]
            counts += 1

    print(f"#{test_case} {counts}")