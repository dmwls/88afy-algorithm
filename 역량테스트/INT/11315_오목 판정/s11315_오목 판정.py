# SWEA 11315 - 오목 판정

def my_push(item) :
    s.append(item)

def my_pop() :
    if len(s) == 0 :
        return
    else :
        return s.pop()

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    field = []
    s = []
    delta_x = [1, 1, 1, 0, -1, -1, -1, 0]
    delta_y = [-1, 0, 1, 1, 1, 0, -1, -1]
    result = "NO"

    for _ in range(n) :
        line = list(input())
        field.append(line)

    for i in range(n) :
        if result != "YES" :
            for j in range(n) :
                my_pop()
                if result != "YES" :
                    if field[i][j] == "o" :
                        my_push(field[i][j])
                        for k in range(8):
                            l = 1
                            while l < 5 :
                                a = i + l * delta_y[k]
                                b = j + l * delta_x[k]
                                if (0 <= a < n) and (0 <= b < n) :
                                    if field[a][b] == "o" :
                                        my_push(field[a][b])
                                        l += 1
                                    else :
                                        while len(s) != 1:
                                            my_pop()
                                        break
                                else :
                                    break
                            if len(s) == 5 :
                                result = "YES"
                                break
                            else :
                                while len(s) != 1:
                                    my_pop()
                else :
                    break
        else :
            break

    print(f"#{test_case} {result}")