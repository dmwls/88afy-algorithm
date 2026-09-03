# SWEA 1204 - 최빈수 구하기

T = int(input())

for test_case in range(1,T+1) :
    x = int(input())
    num_list = list(map(int, input().split()))
    result = []
    counts = [0]*101
    n = len(num_list)
    max_num = 0
    max_idx = 0

    for i in range(n):
        counts[num_list[i]] += 1

    for i in range(len(counts)) :
        if counts[i] >= max_num :
            max_num = counts[i]
            max_idx = i

    print(f'#{x} {max_idx}')

"""
    for i in range(1, 101) :
        counts[i] += counts[i-1]

    for i in range(n-1, -1, -1) :
        counts[num_list[i]] -= 1
        result[counts[num_list[i]]] = num_list[i]
"""

"""
from collections import defaultdict

T = int(input())
for t in range(1, T+1) :
    n = int(input())
    score_list = list(map(int, input().split()))
    counts = defaultdict(int)
    for s in score_list :
        counts[s] += 1
    max_score_list = []
    max_count = max(counts.values())
    max_score_list = [key for key, value in counts.items() if value == max_count]
    result = max(max_score_list)
    print(f'#{n} {result}')
"""