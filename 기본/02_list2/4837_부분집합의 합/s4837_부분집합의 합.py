# SWEA 4837 - 부분집합의 합

def count_sub_set_sum(n, m, i) :
    global result

    if (n > 0) and (m > 0) :
        for j in range(i, 12) :
            if m >= sum(range(num_list[j],num_list[j]+n)) :
                count_sub_set_sum(n-1, m-num_list[j], j+1)
            else :
                break
    elif m == 0 :
        result += 1
    else :
        pass

T = int(input())

for test_case in range(1, T+1) :
    n, m = map(int, input().split())
    num_list = list(range(1, 13))
    result = 0

    count_sub_set_sum(n, m, 0)
            

    print(f"#{test_case} {result}")