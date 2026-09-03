# SWEA 1210 - Ladder1

for test_case in range(10) :
    n = int(input())
    field = []

    for i in range(100) :
        temp = list(map(int, input().split()))
        field.append(temp)

    for i in range(100) :
        start = i
        y = 0
        while (0 <= y <= 99) and (0 <= i <= 99) :
            if field[y][i] == 1 :
                y += 1
            elif field[y][i] == 0 :
                if field[y][i-1] == 1 :
                    while (0 <= y <= 99) and (0 <= i <= 99) :
                        i -= 1
                        if field[y][i-1] == 0 :
                            break
                elif field[y][i+1] == 1 :
                    while (0 <= y <= 99) and (0 <= i <= 99) :
                        i += 1
                        if field[y][i+1] == 0 :
                            break
                else :
                    break
            elif field[y][i] == 2 :
                result = start
                break
            else :
                break

    print(f"#{n} {result}")