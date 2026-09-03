with open("input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

field = [list(map(int, line.split())) for line in lines]

for i in range(10) :
    l = 2 #look 1:right, 2:down, 3:left
    start = i
    y = 0
    while (0 <= y <= 99) and (0 <= i <= 99) :
        print(y,i,field[y][i])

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
            if field[y][i-1] == 1 :
                while (0 <= y <= 99) and (0 <= i-1 <= 99) :
                    if field[y][i-1] == 0 :
                        l = 2
                        break
                    i -= 1
            elif field[y][i+1] == 1 :
                while (0 <= y <= 99) and (0 <= i+1 <= 99) :
                    if field[y][i+1] == 0 :
                        l = 2
                        break
                    i += 1            
            else :
                if y+1 <= 99 :
                    if field[y+1][i] == 2 :
                        result = start
                        break
                    elif field[y+1][i] == 1 :
                        y += 1
                else :
                    break


"""        
        if field[y][i] == 0 :
            if field[y][i-1] == 1 :
                while (0 <= y <= 99) and (0 <= i-1 <= 99) :
                    if field[y][i-1] == 0 :
                        break
                    i -= 1
            elif field[y][i+1] == 1 :
                while (0 <= y <= 99) and (0 <= i+1 <= 99) :
                    if field[y][i+1] == 0 :
                        break
                    i += 1
            else :
                break
        elif field[y][i] == 2 :
            result = start
            break
        elif field[y][i] == 1 :
            y += 1
        else :
            break
"""

# print(f"# {result}")
