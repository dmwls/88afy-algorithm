# SWEA 4128 - 요리사

def generate_combinations(nums, k) :
    def backtrack(start, combination) :
        if len(combination) == k :
            result.append(combination[:])
            return

        for i in range(start, len(nums)) :
            if len(combination) == 0 :
                if i != 0 :
                    break
            combination.append(nums[i])
            backtrack(i + 1, combination)
            combination.pop()

    result = []
    backtrack(0, [])
    return result

def calc_score(food_combinations, nums, min_score) :
    for i in food_combinations :
        a = i[:]
        b = []
        for j in nums :
            if j not in i :
                b.append(j)

        for a1 in 



T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    table = []
    min_score = float('inf')

    for _ in range(n) :
        line = list(map(int, input().split()))
        table.append(line)

    nums = list(range(n))
    k = n//2

    food_combinations = generate_combinations(nums, k)

    
    

















'''
def cook(food_list, menu_a, menu_b, pick_food = None, m = 0) :
    if pick_food != None :
        if m == 1:
            menu_a.append(pick_food)
        else :
            menu_b.append(pick_food)
    if len(menu_a) == n//2 :
        while len(food_list) > 0 :
            menu_b.append(food_list.pop())
            # 점수 계산
    elif len(menu_b) == n//2 :
        while len(food_list) > 0 :
            menu_a.append(food_list.pop())
            # 점수 계산
    pick_food = food_list.pop()
    cook(food_list, menu_a, menu_b, pick_food, 1)
    cook(food_list, menu_a, menu_b, pick_food, 2)
'''