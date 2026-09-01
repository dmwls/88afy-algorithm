# SWEA 6485 - 삼성시의 버스 노선

T = int(input())

for test_case in range(1, T + 1):
    n = int(input())

    diff = [0] * 5002
    for _ in range(n):
        a, b = map(int, input().split())
        diff[a] += 1
        diff[b + 1] -= 1

    c_list = [0] * 5001
    for i in range(1, 5001):
        c_list[i] = c_list[i - 1] + diff[i]

    x_list = []
    p = int(input())
    for i in range(p) :
        x = int(input())
        x_list.append(x)

    print(f"#{test_case}", end="")
    for i in range(p) :
        print(f" {c_list[x_list[i]]}", end="")
    print()