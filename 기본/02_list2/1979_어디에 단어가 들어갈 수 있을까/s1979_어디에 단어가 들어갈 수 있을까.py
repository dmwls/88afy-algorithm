# SWEA 1979 - 어디에 단어가 들어갈 수 있을까

T = int(input())

for test_case in range(1, T+1) :
    n, k = map(int, input().split())
    field = []

    for i in range(n) :
        temp = list(map(int, input().split()))
        field.append(temp)

    result = 0

    for i in range(n) :
        for j in range(n) :
                counts = 0
                for l in range(k) :
                    if ((j+l)<n) :
                        if field[i][j+l] == 1 :
                            counts += 1
                        else :
                            break
                if (counts == k) :
                    if (((j+k) >= n) or (field[i][j+k] == 0)) and (((j-1)<0) or  (field[i][j-1] == 0)) :
                        result += 1

                counts = 0
                for l in range(k) :
                    if ((i+l)<n) :
                        if field[i+l][j] == 1 :
                            counts += 1
                        else :
                            break
                if (counts == k) :
                    if (((i+k) >= n) or (field[i+k][j] == 0)) and (((i-1)<0) or (field[i-1][j] == 0)) :
                        result += 1


    print(f"#{test_case} {result}")