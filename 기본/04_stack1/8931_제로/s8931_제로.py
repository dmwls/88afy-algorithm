# SWEA 8931 - 제로

def my_push(item):
    s.append(item)

def my_pop():
    if len(s) == 0 :
        return
    else :
        return s.pop()

T = int(input())

for test_case in range(1,T+1) :
    k = int(input())

    for i in range(k) :
        data = int(input())
        if data == 0 :
            my_pop()
        else :
            my_push(data)

    result = sum(s)

    print(f"#{test_case} {result}")