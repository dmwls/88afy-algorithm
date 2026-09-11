# SWEA 12712 - 파리퇴치3

T = int(input())

for test_case in range(1,T+1) :
    n, m = map(int, input().split())
    field = []
    delta_x = [[1, 0, -1, 0], [1, 1, -1, -1]]
    delta_y = [[0, 1, 0, -1], [-1, 1, 1, -1]]
    max_catch = 0

    for _ in range(n) :
        line = list(map(int, input().split()))
        field.append(line)

    for i in range(n) :
        for j in range(n) :
            for a in range(2) :
                counts = 0
                for b in range(4) :
                    for c in range(1, m) :
                        check_x = j + c * delta_x[a][b]
                        check_y = i + c * delta_y[a][b]
                        if (0 <= check_x < n) and (0 <= check_y < n) :
                            counts += field[check_y][check_x]
                counts += field[i][j]
                if counts > max_catch :
                    max_catch = counts

    print(f"#{test_case} {max_catch}")