# SWEA 1974 - 스도쿠 검증

T = int(input())

for test_case in range(1, T+1) :
    field = []
    for _ in range(9) :
        temp = list(map(int, input().split()))
        field.append(temp)

    result = 1

    for i in range(9) :
        b = 0
        a = sum(field[i])
        for j in range(9) :
            b += field[j][i]

        if (a != 45) or (b != 45) :
            result = 0

    for i in range(0,9,3) :
        for j in range(0,9,3):
            c = 0
            for k in range(3) :
                c += field[i][j+k]
                c += field[i+1][j+k]
                c += field[i+2][j+k]
            if c != 45 :
                result = 0

    print(f"#{test_case} {result}")