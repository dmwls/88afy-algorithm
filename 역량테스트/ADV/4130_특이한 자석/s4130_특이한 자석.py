# SWEA 4130 - 특이한 자석

def turn(i, j) :
    for k in range(3) :
        focus_temp[i][k] = (focus[i][k] - j) % 8

def right_turn(i, j) :
    if ((i+1) < 4) and (magnetics[i][focus[i][2]] != magnetics[i+1][focus[i+1][0]]) :
        turn(i+1, -j)
        right_turn(i+1, -j)

def left_turn(i, j) :
    if ((i-1) >= 0) and (magnetics[i][focus[i][0]] != magnetics[i-1][focus[i-1][2]]) :
        turn(i-1, -j)
        left_turn(i-1, -j)

T = int(input())

for test_case in range(1,T+1) :
    k = int(input())
    magnetics = []
    focus = [[6, 0, 2] for _ in range(4)]
    answer = 0

    for _ in range(4) :
        line = list(map(int, input().split()))
        magnetics.append(line)

    for _ in range(k) :
        focus_temp = [[0,0,0],[0,0,0],[0,0,0],[0,0,0]]
        for i in range(4) :
            for j in range(3) :
                focus_temp[i][j] = focus[i][j]
        a, b = map(int, input().split())
        a -= 1
        turn(a, b)
        right_turn(a, b)
        left_turn(a, b)
        for i in range(4) :
            for j in range(3) :
                focus[i][j] = focus_temp[i][j]

    for i in range(4) :
        if magnetics[i][focus[i][1]] == 1:
            answer += 2**i


    print("#{} {}" .format(test_case, answer))