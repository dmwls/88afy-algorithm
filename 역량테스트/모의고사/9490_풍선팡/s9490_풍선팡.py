# SWEA 9490 - 풍선팡

T = int(input())

for test_case in range(1,T+1) :
    n, m = map(int, input().split())
    field = []
    delta_x = [1, 0, -1, 0]
    delta_y = [0, 1, 0, -1]
    max_counts = 0

    for _ in range(n):
        line = list(map(int, input().split()))
        field.append((line))

    for i in range(n) :
        for j in range(m) :
            a = field[i][j]
            counts = a
            for k in range(4) :
                for l in range(1, a+1) :
                    check_y = i + l * delta_y[k]
                    check_x = j + l * delta_x[k]
                    if (0 <= check_y < n) and (0 <= check_x < m) :
                        counts += field[check_y][check_x]
            if counts > max_counts :
                max_counts = counts

    print(f"#{test_case} {max_counts}")