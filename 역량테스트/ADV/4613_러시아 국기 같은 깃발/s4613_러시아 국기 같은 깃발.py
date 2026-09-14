# SWEA 4613 - 러시아 국기 같은 깃발

def generate_flag() :
    def backtrack(white, blue, red) :
        if (white + blue + red) == n :
            result.append([white, white + blue, white + blue + red])
            return

        backtrack(white + 1, blue, red)
        backtrack(white, blue + 1, red)
        backtrack(white, blue, red + 1)

    result = []
    white, blue, red = 1, 1, 1
    backtrack(white, blue, red)
    return result




T = int(input())

for test_case in range(1,T+1) :
    n, m = map(int, input().split())
    flag = []
    counts = []
    nums = []

    for _ in range(n) :
        line = list(input())
        flag.append(line)

    for i in range(1, n - 1) :
        for j in range(1, n - i) :
            k = n - i - j
            nums.append([i, i + j, i + j + k])

    # nums = generate_flag()

    for i in range(len(nums)) :
        count = 0
        for j in range(n) :
            for k in flag[j] :
                if j < nums[i][0] :
                    if k != "W" :
                        count += 1
                elif j < nums[i][1] :
                    if k != "B" :
                        count += 1
                else :
                    if k != "R" :
                        count += 1
        counts.append(count)

    answer = min(counts)

    print("#{} {}".format(test_case, answer))