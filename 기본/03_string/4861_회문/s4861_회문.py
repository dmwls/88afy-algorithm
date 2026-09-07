# SWEA 4861 - 회문

T = int(input())

for t in range(1, T+1) :
    n, m = map(int, input().split())
    list_text = []
    answer = []
    fin_answer = ''
    for _ in range(n) :
        line = [x for x in input()]
        list_text.append(line)
    for i in range(n) :
        for j in range(n) :
            if j+m <= n :
                text_1 = list_text[i][j:j+m]
            if i+m <= n :
                text_2 = [list_text[k][j] for k in range(i, i+m)]

            text_1_r = text_1[::-1]
            text_2_r = text_2[::-1]
            
            if text_1 == text_1_r :
                answer = text_1
                break
            elif text_2 ==  text_2_r :
                answer = text_2
                break
            else :
                continue
    for i in answer :
        fin_answer += i
    print(f'#{t} {fin_answer}')