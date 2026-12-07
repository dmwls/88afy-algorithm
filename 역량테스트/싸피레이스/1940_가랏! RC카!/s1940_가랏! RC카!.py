T=int(input())

for test_case in range(1, T+1):
    n = int(input())
    distance = 0
    speed = 0

    for _ in range(n):
        a = list(map(int, input().split()))

        if a[0] == 1 :
            speed += a[1]
        elif a[0] == 2 :
            if speed >= a[1] :
                speed -= a[1]
            else :
                speed = 0
        distance += speed

    print(f"#{test_case} {distance}")