# SWEA 1221 - GNS

T = int(input())

for test_case in range(1,T+1) :
    temp = list(input().split())
    n = int(temp[1])

    data = list(map(str, input().split()))

    num_str = ["ZRO", "ONE", "TWO", "THR", "FOR", "FIV", "SIX", "SVN", "EGT", "NIN"]
    counts = [0]*10

    for i in range(n):
        for j in range(10) :
            if data[i] == num_str[j] :
                counts[j] += 1
                break

    print(f"#{test_case} ", end = "")
    for i in range(10) :
            for j in range(counts[i]) :
                print(f" {num_str[i]}", end = "")
    print()