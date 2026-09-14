# SWEA 1952 - 수영장

def generate_cost() :
    def backtrack(start, cost) :
        if start >= 12 :
            result.append(cost)
            return
        elif use_date[start] != 0 :
            cost += three
            backtrack(start+3, cost)
            cost -= three
            if use_date[start] > day_or_month :
                cost += month
                backtrack(start+1, cost)
            else :
                cost += use_date[start] * day
                backtrack(start+1, cost)
        else :
            backtrack(start+1, cost)

    result = []
    start = 0
    backtrack(start,0)
    min_cost = min(result)
    return min_cost


T = int(input())

for test_case in range(1,T+1) :
    day, month, three, year = map(int, input().split())
    use_date = list(map(int, input().split()))
    day_or_month = month//day
    cost_1, cost_2 = 0, 0

    for i in range(12) :
        if use_date[i] == 0 :
            continue
        else :
            cost_1 += use_date[i] * day
            if use_date[i] > day_or_month :
                cost_2 += month
            else :
                cost_2 += use_date[i] * day
    if cost_1 == 0 :
        cost_1 = float('inf')
    if cost_2 == 0 :
        cost_2 = float('inf')
    cost_3 = generate_cost()
    answer = min(cost_1, cost_2, cost_3, year)

    print("#{} {}".format(test_case, answer))

        
