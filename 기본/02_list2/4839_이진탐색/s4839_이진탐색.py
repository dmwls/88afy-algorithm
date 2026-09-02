# SWEA 4839 - 이진탐색

def bin_search(l, r, a, count) :
    c = int((l+r)/2)
    count += 1
    if c > a :
        r = c
    elif c < a :
        l = c
    else :
        return count
    return bin_search(l, r, a, count)





T = int(input())

for t in range(1, T+1) :
    l = 1
    r, a, b = map(int, input().split())
    count_a = 0
    count_b = 0
    count_a = bin_search(l, r, a, count_a)
    count_b = bin_search(l, r, b, count_b)
    if count_a < count_b :
        winner = 'A'
    elif count_a > count_b :
        winner = 'B'
    else :
        winner = 0
    print(f'#{t} {winner}')