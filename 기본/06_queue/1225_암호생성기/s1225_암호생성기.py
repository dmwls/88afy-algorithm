# SWEA 1225 - 암호생성기

from collections import deque

T = 10

for test_case in range(1,T+1) :
    case_num = int(input())
    q = deque(map(int, input().split()))
    b = True

    while b :
        for i in range(1,6) :
            a = q.popleft()
            if a > i :
                q.append(a-i)
            else :
                q.append(0)
                b = False
                break

    print()
    result = ' '.join(map(str, list(q)))
    print('#{} {}'.format(test_case, result))