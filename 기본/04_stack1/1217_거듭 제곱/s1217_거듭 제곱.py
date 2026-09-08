# SWEA 1217 - 거듭 제곱

def power(n,m) :
    if m == 0 :
        return 1
    else :
        current = n*power(n, m-1)
        return current

T = 10

for test_case in range(1,T+1) :
    x = int(input())
    n, m = map(int, input().split())

    result = power(n,m)

    print(f"#{x} {result}")