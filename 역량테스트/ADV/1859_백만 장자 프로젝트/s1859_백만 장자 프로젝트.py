# SWEA 1859 - 백만 장자 프로젝트

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    num_list = list(map(int, input().split()))
    answer = 0
    max_price = max(num_list)
    k = 0

    for i in range(n) :
        if num_list[i] == max_price :
            for j in range(k,i) :
                answer += num_list[i] - num_list[j]
            k = i + 1
            if len(num_list[k:]) > 0 :
                max_price = max(num_list[k:])
    print("#{} {}".format(test_case, answer))




'''
T = int(input())
for t in range(1, T+1) :
    n = int(input())
    price  = list(map(int, input().split()))
    gain = 0
    temp_list = price
    cutting = []
    max_price = max(temp_list)
    for i in range(0,n) :
        j = price[i]
        cutting.append(j)
        if j == max_price :
            for x in cutting :
                gain += (j-x)
            temp_list = price[i+1:]
            cutting = []
            if len(temp_list) > 0 :
                max_price = max(temp_list)
    print(f'#{t} {gain}')
'''