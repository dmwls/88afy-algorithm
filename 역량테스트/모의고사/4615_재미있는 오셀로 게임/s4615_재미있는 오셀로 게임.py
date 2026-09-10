# SWEA 4615 - 재미있는 오셀로 게임

T = int(input())

for test_case in range(1,T+1) :
    n, m = map(int, input().split())
    field = [[0]*n for _ in range(n)]
    x = n//2
    field[x-1][x-1], field[x][x] = 2, 2
    field[x-1][x], field[x][x-1] = 1, 1

    for _ in range(m) :
        a, b, c = map(int, input().split())
        a, b = a-1, b-1
        field[a][b] = c

        # 3,6,9,12
        delta_x = [1, 1, 1, 0, -1, -1, -1, 0]
        delta_y = [-1, 0, 1, 1, 1, 0, -1, -1]

        for i in range(8) :
            for j in range(1, n) :
                check_a = a + j * delta_x[i]
                check_b = b + j * delta_y[i]

                if (0 <= check_a < n) and (0 <= check_b < n) :
                    if (field[check_a][check_b] == field[a][b]) :
                        for k in range(1, j) :
                            change_a = a + k * delta_x[i]
                            change_b = b + k * delta_y[i]
                            if field[change_a][change_b] != c :
                                field[change_a][change_b] = c
                            else :
                                break
                        break
                    elif (field[check_a][check_b] == 0) :
                        break
                else :
                    break


    num1 = 0
    num2 = 0

    for i in range(n) :
        for j in range(n) :
            if field[i][j] == 1 :
                num1 += 1
            elif field[i][j] == 2 :
                num2 += 1

    print(f"#{test_case} {num1} {num2}")