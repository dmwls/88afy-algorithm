# SWEA 3143 - 가장 빠른 문자열 타이핑

T = int(input())

for test_case in range(1,T+1) :
    a, b = map(str, input().split())

    n = len(a)
    result = n
    m = len(b)
    i = 0

    while i < n :
        check = 0
        for j in range(m) :
            if (i+m) <= n :
                if a[i+j] == b[j] :
                    check = 1
                else :
                    check = 0
                    break
            else: break

        if check == 1 :
            result -= (m-1)
            i += (m-1)
        i += 1

    print(f"#{test_case} {result}")