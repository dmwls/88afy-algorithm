# SWEA 5432 - 쇠막대기 자르기

def my_push(item):
    s.append(item)

def my_pop():
    if len(s) == 0 :
        return
    else :
        return s.pop()

T = int(input())

for test_case in range(1,T+1) :
    data = list(map(str,input()))
    n = len(data)
    s = []
    result = 0
    counts = 0

    for i in range(n) :
        if data[i] == "(" :
            my_push(data[i])
        elif data[i] == ")" :
            my_pop()
            if data[i-1] == ")" :
                counts += 1
            else :
                counts += len(s)

    result = counts
    print(f"#{test_case} {result}")