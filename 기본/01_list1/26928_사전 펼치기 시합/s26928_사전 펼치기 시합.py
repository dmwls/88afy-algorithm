# SWEA - 사전 펼치기 시합

def binary_search(n, key) :
    start = 1
    end = n
    counts = 0
    
    while start <= end :
        counts += 1
        middle = (start + end)//2
        if middle == key :
            return counts
        elif middle > key :
            end = (start + end)//2
        else :
            start = (start + end)//2
    return-1

T = int(input())

for test_case in range(1,T+1) :
    n, a, b = map(int, input().split())

    counts_a = binary_search(n, a)
    counts_b = binary_search(n, b)

    if counts_a > counts_b :
        result = "B"
    elif counts_a < counts_b :
        result = "A"
    else :
        result = 0

    print(f"#{test_case} {result}")