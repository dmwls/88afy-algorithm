# SWEA 26953 - 화물 입고 코드 점검

T = int(input())

for test_case in range(1,T+1) :
    base = str(input())
    data = str(input())
    num_base = len(base)
    counts = [0]*num_base
    max_count = 0

    for i in range(num_base) :
        for j in data :
            if base[i] == j :
                counts[i] += 1
                if counts[i] > max_count :
                    max_count = counts[i]

    print(f"#{test_case} {max_count}")