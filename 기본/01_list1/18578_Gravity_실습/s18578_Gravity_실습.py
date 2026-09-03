# SWEA 18578 - Gravity_실습

T = int(input())

for test_case in range(1, T + 1):
    width = int(input())
    box_input = list(map(int, input().split()))

    after_rotate = [0] * 100
    max_drop = 0
    heigth = 0

    for i in range(width-1, -1, -1) :
        for j in range(box_input[i]) :
            gap = heigth - after_rotate[j]
            after_rotate[j] += 1
            max_drop = max(max_drop, gap)
        heigth += 1

    print(f"#{test_case} {max_drop}")