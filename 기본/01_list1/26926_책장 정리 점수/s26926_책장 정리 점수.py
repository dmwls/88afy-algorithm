# SWEA 26926 - 책장 정리 점수

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    book = list(map(int, input().split()))
    scores = [0]*n
    max_score = 0

    for i in range(n) :
        score = 0
        for j in range(i+1, n) :
            if book[i] > book[j] :
                score += 1
        scores[i] = score

    for i in range(n) :
        if scores[i] > max_score :
            max_score = scores[i]

    print(f"#{test_case} {max_score}")