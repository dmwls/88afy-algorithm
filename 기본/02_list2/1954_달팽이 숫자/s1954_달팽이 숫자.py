# SWEA 1954 - 달팽이 숫자

def num_lotate(num_list, n, result, m=0):
    for i in range(m, n-m) :
        result[m][i] = num_list.pop(0)
    for i in range(1+m, n-m) :
        result[i][n-m-1] = num_list.pop(0)
    for i in range(n-m-2, m-1, -1) :
        result[n-m-1][i] = num_list.pop(0)
    for i in range(n-m-2, m, -1) :
        result[i][m] = num_list.pop(0)
    m += 1
    if 2*m >= n :
        return result
    else :
        return num_lotate(num_list, n, result, m)




T = int(input())

for t in range(1, T+1):
    n = int(input())
    num_list = [i for i in range(1, n**2+1)]
    result = [[0] * n for i in range(1, n+1)]
    answer = num_lotate(num_list, n, result)
    print(f'#{t}')
    for i in answer :
        for j in i :
            print(j, end=' ')
        else :
            print()