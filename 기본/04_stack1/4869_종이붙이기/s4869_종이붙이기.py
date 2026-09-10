# SWEA 4869 - 종이붙이기


"""
1 = 1
3 = 1:1*3
5 = 1:2*3 - 1
11 = 1:3*3 + 2:1*2
21 = 2:3*9 - 6
"""

# p(n) = p(n-1) + 2*P(n-2)

def paper(n) :
    if n >= 3 and memo[n] == 0 :
        memo[n] = paper(n-1) + 2*paper(n-2)
    return memo[n]

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    n //= 10

    memo = [0] * (n + 1)
    memo[0] = 0
    memo[1] = 1
    memo[2] = 3

    result = paper(n)

    print(f"#{test_case} {result}")