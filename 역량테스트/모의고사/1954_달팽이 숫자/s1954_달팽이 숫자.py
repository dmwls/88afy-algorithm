# SWEA 1954 - 달팽이 숫자

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    temp = list(range(1,n**2+1))
    num_list = temp[::-1]
    result = [[0]*n for i in range(n)]
    i = 0

    while i <= n//2 :
        for j in range(i, n-i):
            result[i][j] = num_list.pop()
        for j in range(i+1, n-i) :
            result[j][n-i-1] = num_list.pop()
        for j in range(n-i-2, i-1, -1) :
            result[n-i-1][j] = num_list.pop()
        for j in range(n-i-2, i, -1) :
            result[j][i] = num_list.pop()
        i += 1

    print(f"#{test_case}")
    for i in range(n) :
        temp = " ".join(map(str, result[i]))
        print(temp)