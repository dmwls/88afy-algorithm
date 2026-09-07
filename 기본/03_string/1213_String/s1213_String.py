# SWEA 1213 - String

T = 10

for test_case in range(1,T+1) :
    n = int(input())
    a = str(input())
    b = str(input())
    b.lower()
    counts = 0
    check = 1

    for i in range(len(b)-len(a)+1) :
        for j in range(len(a)) :
            if b[i+j] == a[j] :
                check = 1
            else :
                check = 0
                break
        if check == 1 :
            counts += 1
    
    print(f"#{n} {counts}")