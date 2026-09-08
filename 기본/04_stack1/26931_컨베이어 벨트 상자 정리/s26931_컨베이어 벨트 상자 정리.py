# SWEA 26931 - 컨베이어 벨트 상자 정리

def my_push(item):
    s.append(item)

def my_pop():
    if len(s) == 0 :
        return
    else :
        return s.pop()

T = int(input())

for test_case in range(1,T+1) :
    data = list(map(str, input()))
    s = []
    n = len(data)
    i = 0

    while i < n :
        if len(s) > 0 :
            if s[-1] == data[i] :
                my_pop()
                i += 1
                continue
        my_push(data[i])
        i += 1

    print(f"#{test_case} {len(s)}")