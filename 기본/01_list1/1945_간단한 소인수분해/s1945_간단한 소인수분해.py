# SWEA 1945 - 간단한 소인수분해

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    num_list = [2,3,5,7,11]
    result = [0]*5
    
    for i in range(len(num_list)) :
        while n%num_list[i] == 0 :
            n = (n//num_list[i])
            result[i] += 1

    print(f"#{test_case}", end = "")
    for i in range(len(result)) :
        print(f" {result[i]}", end = "")
    print()