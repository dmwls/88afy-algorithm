# SWEA 1215 - 회문1

T = 10

for test_case in range(1, T+1):
    n = int(input())
    field = []
    for i in range(8):
        temp = list(map(str, input()))
        field.append(temp)

    check = 0
    counts = 0

    for i in range(8):
        for j in range(8):
            check = 0
            for k in range(n//2):
                if (j+n-1) <= 7 :
                    if field[i][j+k] == field[i][j+n-1-k]:
                        check = 1
                    else:
                        check = 0
                        break
                else :
                    break
            if check == 1:
                counts += 1

            check = 0
            for k in range(n//2):
                if (i+n-1) <= 7 :
                    if field[i+k][j] == field[i+n-1-k][j]:
                        check = 1
                    else:
                        check = 0
                        break
                else :
                    break
            if check == 1:
                counts += 1

    print(f"#{test_case} {counts}")