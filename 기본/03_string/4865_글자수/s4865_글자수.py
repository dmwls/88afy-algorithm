# SWEA 4865 - 글자수

T = int(input())

for t in range(1, T+1) :
    answer = 0
    str1 = input()
    str2 = input()
    base = set(str1)
    result = {}
    for i in base :
        count = 0
        for j in str2 :
            if i == j :
                count += 1
        result[i] = count

    max_num = 0
    answer = 0
    for k, v in result.items() :
        max_num = max(max_num, v)
        if v == max_num :
            answer = v

    print(f'#{t} {answer}')