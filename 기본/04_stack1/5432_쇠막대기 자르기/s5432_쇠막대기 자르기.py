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
    s = []
    result = 0
    counts = 0

    for i in data :
        if i == "(" :
            my_push(i)
        elif i == ")" :
            pass

    print(f"#{test_case} {result}")

    # 스택의 길이만큼 더하기, 끝단 보정