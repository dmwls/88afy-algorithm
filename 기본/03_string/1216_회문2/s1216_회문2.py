# SWEA 1216 - 회문2

T = 10

for test_case in range(1,T+1) :
    n = int(input())
    field = []
    for i in range(100) :
        temp = list(map(str, input()))
        field.append(temp)

    check = 0
    result = 1


    for k in range(100,0,-1) :
        l = k//2
        for i in range(100) :
            for j in range(100) :
                check = 0
                for m in range(l) :
                    if (j+k-1) <= 99:
                        if field[i][j+m] == field[i][j+k-1-m] :
                            check = 1
                        else :
                            check = 0
                            break
                    else :
                        break
                if check == 1 :
                    result = k
                    break

                check = 0
                for m in range(l) :
                    if (i+k-1) <= 99 :
                        if field[i+m][j] == field[i+k-1-m][j] :
                            check = 1
                        else :
                            check = 0
                            break
                    else :
                        break
                if check == 1 :
                    result = k
                    break
            if result != 1 :
                break
        if result != 1 :
            break
        
    print(f"#{n} {result}")