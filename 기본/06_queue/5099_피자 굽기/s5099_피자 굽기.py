# SWEA 5099 - 피자 굽기

from collections import deque

T = int(input())

for test_case in range(1,T+1) :
    n, m = map(int, input().split())
    pizza = list(map(int, input().split()))
    pizza_idx = list(range(m))
    q = deque()

    while True :
        if len(q) != n :
            if pizza_idx :
                while len(q) != n :
                    q.appendleft(pizza_idx.pop(0))

        if len(pizza_idx) == 0 :
            if len(q) == 1 :
                result = q.pop()
                break

        first = q.pop()
        pizza[first] //= 2
        if pizza[first] == 0 :
            if pizza_idx :
                q.appendleft(pizza_idx.pop(0))
        else :
            q.appendleft(first)

    print("#{} {}".format(test_case, result+1))