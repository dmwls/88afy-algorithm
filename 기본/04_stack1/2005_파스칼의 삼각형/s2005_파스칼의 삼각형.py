# SWEA 2005 - 파스칼의 삼각형

def pas_tri(n) :
    line = [0]*n
    if n == 1 :
        print(1)
        return [1]

    before_line = pas_tri(n-1)
    for i in range(n) :
        if (i == 0) or (i == n-1) :
            line[i] = 1
        else :
            line[i] = before_line[i-1] + before_line[i]

    result = " ".join(map(str, line))

    print(result)
    return line

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())

    print(f"#{test_case}")
    pas_tri(n)
