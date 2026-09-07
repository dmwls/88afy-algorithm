# SWEA 4864 - 문자열 비교

T = int(input())

for t in range(1, T+1) :
    answer = 0
    str1 = input()
    str2 = input()
    if str1 in str2 :
        answer = 1
    else :
        answer = 0
    print(f'#{t} {answer}')