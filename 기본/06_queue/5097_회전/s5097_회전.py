# SWEA 5097 - 회전

from collections import deque

T = int(input())

for test_case in range(1,T+1) :
    n,m = map(int, input().split())
    q = list(map(int,input().split()))
    answer = q[(m)%n]
    print("#{} {}".format(test_case, answer))