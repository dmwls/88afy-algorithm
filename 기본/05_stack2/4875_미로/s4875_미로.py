# SWEA 4875 - 미로

def my_push(item) :
    s.append(item)

def my_pop() :
    if len(s) == 0 :
        return
    else :
        return s.pop()

def go() :
    y, x = s[-1]
    counts = 0
    for i in range(4) :
        new_x = x + delta_x[i]
        new_y = y + delta_y[i]
        if (0 <= new_x < n) and (0 <= new_y < n) :
            if field[new_y][new_x] == 0 :
                if (new_y,new_x) not in s :
                    my_push((new_y,new_x))
                    a = go()
                    if a == 1 :
                        return 1
            elif field[new_y][new_x] == 3 :
                counts += 1
                return 1
    my_pop()


T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    field = []
    delta_x = [1, 0, -1, 0]
    delta_y = [0, 1, 0, -1]
    s = []
    result = 0

    for _ in range(n) :
        line = list(map(int, input()))
        field.append(line)

    for i in range(n) :
        for j in range(n) :
            if field[i][j] == 2 :
                start = (i, j)
                my_push(start)
            elif field[i][j] == 3 :
                end = (i, j)

    result = go()
    if result == None :
        result = 0

    print(f"#{test_case} {result}")