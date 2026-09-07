# SWEA 1989 - 초심자의 회문 검사

T = int(input())

for test_case in range(1,T+1) :
    pal = str(input())
    num_pal = len(pal)
    result = 1

    for i in range((num_pal)//2) :
        if pal[i] != pal[-i-1] :
            result = 0

    print(f"#{test_case} {result}")