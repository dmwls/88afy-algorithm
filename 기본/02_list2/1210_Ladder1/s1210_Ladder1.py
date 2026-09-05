# SWEA 1210 - Ladder1

for test_case in range(10) :
    n = int(input())
    field = []

    for i in range(100) :
        temp = list(map(int, input().split()))
        field.append(temp)

    result = 0
    for i in range(100) :
        l = 2 #look 1:right, 2:down, 3:left
        start = i
        y = 0
        while (0 <= y <= 99) and (0 <= i <= 99) and (field[y][i] == 1) and (result == 0) :

            if l == 1 :
                while (0 <= y <= 99) and (0 <= i+1 <= 99) :
                    if field[y][i+1] == 0 :
                        l = 2
                        break
                    i += 1
            elif l == 3 :
                while (0 <= y <= 99) and (0 <= i-1 <= 99) :
                    if field[y][i-1] == 0 :
                        l = 2
                        break
                    i -= 1
            elif l == 2 :
                if (i >= 1) and (field[y][i-1] == 1) :
                    while (0 <= y <= 99) and (0 <= i-1 <= 99) :
                        if field[y][i-1] == 0 :
                            l = 2
                            break
                        i -= 1
                    y += 1
                elif (i <= 98) and (field[y][i+1] == 1) :
                    while (0 <= y <= 99) and (0 <= i+1 <= 99) :
                        if field[y][i+1] == 0 :
                            l = 2
                            break
                        i += 1
                    y += 1            
                else :
                    if y+1 <= 99 :
                        if field[y+1][i] == 2 :
                            result = start
                            break
                        elif field[y+1][i] == 1 :
                            y += 1
                    else :
                        break

    print(f"#{n} {result}")