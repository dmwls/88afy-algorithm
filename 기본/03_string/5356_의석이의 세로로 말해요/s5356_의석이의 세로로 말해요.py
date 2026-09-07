# SWEA 5356 - 의석이의 세로로 말해요

T = int(input())

for test_case in range(1,T+1) :
    words = []
    max_len = 0
    result = ""
    for i in range(5) :
        temp = list(map(str, input()))
        words.append(temp)
        if max_len < len(temp) :
            max_len = len(temp)

    for i in range(max_len) :
        for j in range(5) :
            if len(words[j]) >= i+1 :
                result += words[j][i]

    print(f"#{test_case} {result}")