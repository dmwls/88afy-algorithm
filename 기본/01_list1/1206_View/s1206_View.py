# SWEA 1206 - View

for test_case in range(1, 11) :
    n = int(input())
    num_list = list(map(int, input().split()))
    result = 0
    j_list = [-2, -1, 1, 2]

    for i in range(2, n-2) :
        scores = []
        score = 0
        if (num_list[i-2] < num_list[i]) and (num_list[i-1] < num_list[i]) and (num_list[i+2] < num_list[i]) and (num_list[i+1] < num_list[i]):
            for j in  j_list:
                if j != 0:
                    scores.append(num_list[i] - num_list[i+j])

            score = min(scores)
        result += score

    print(f"#{test_case} {result}")