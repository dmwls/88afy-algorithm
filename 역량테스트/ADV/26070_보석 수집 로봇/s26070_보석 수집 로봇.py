# SWEA 26070 - 보석 수집 로봇

def asd() :
    for i in range(m) :
        a, b = jem[i][0], jem[i][1]
        


T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    field = []
    num_m = 0
    m = 0
    now = [0, 0]
    look = [[1, 0],[0, 1],[-1, 0],[0, -1]]
    look_idx = 0
    
    for _ in range(n) :
        line = list(map(int, input().split()))
        field.append(line)
        num_m += sum(line)

    while num_m > 0 :
        m += 1
        num -= m

    jem = [0]*m

    for i in range(n) :
        for j in range(n) :
            if field[i][j] != 0 :
                jem[field[i][j]-1] = [i, j]

    for i in range(m) :
        a,b = jem[i][0], jem[i][1]
        for j in range(a) :
            if field[j][b] == 0 :
