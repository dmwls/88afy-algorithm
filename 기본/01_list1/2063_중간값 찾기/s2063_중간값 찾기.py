# SWEA 2063 - 중간값 찾기

n = int(input())

num_list = list(map(int, input().split()))

for i in range(n) :
    for j in range(n-i-1) :
        if num_list[j] > num_list[j+1] :
            num_list[j], num_list[j+1] = num_list[j+1], num_list[j]

print(num_list[(n//2)])