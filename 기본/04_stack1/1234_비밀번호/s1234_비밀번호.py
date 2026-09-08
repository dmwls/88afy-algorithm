# SWEA 1234 - 비밀번호

def my_push(item):
    s.append(item)

def my_pop():
    if len(s) == 0 :
        return
    else :
        return s.pop()

T = 10

for test_case in range(1,T+1) :
    n, m = map(int, input().split())
    data = list(map(int, str(m)))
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

    result = int("".join(map(str,s)))

    print(f"#{test_case} {result}")