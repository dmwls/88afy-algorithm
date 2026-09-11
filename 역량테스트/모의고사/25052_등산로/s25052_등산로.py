# SWEA 25052 - 등산로

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    field = []
    delta_x = [1, 0, -1, 0]
    delta_y = [0, 1, 0, -1]
    max_len = 0

    for _ in range(n) :
        line = list(map(int, input().split()))
        field.append(line)

    for i in range(n) :
        for j in range(n) :
            counts = 1
            now_value = field[i][j]
            now_y = i
            now_x = j
            while True :
                new_x = None
                new_y = None
                for k in range(4) :
                    a = now_y + delta_y[k]
                    b = now_x + delta_x[k]
                    if (0 <= a < n) and (0 <= b < n) :
                        if field[a][b] < now_value :
                            now_value = field[a][b]
                            new_y = a
                            new_x = b
                if (new_x == None) and (new_y == None) :
                    if counts > max_len :
                        max_len = counts
                    break
                else :
                    now_y = new_y
                    now_x = new_x
                    counts += 1

    print(f"#{test_case} {max_len}")