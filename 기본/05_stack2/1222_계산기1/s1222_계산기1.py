# SWEA 1222 - 계산기1

def my_push(s, item) :
    s.append(item)

def my_pop(s) :
    if len(s) == 0 :
        return
    else :
        return s.pop()

T = 10

for test_case in range(1,T+1):
    n = int(input())
    data = list(map(str, input()))
    s1 = []
    s2 = []
    postfix = []
    result = 0

    for i in data :
        if i == "+" :
            if len(s1) == 1:
                postfix.append(my_pop(s1))
                my_push(s1, i)
            else :
                my_push(s1, i)
        else :
            postfix.append(int(i))
    postfix.append((my_pop(s1)))

    for i in postfix :
        op1 = 0
        op2 = 0
        op3 = 0
        if i == "+" :
            op2 = my_pop(s2)
            op1 = my_pop(s2)
            op3 = op1 + op2
            my_push(s2, op3)
        else :
            my_push(s2, i)

    result = my_pop(s2)

    print(f"#{test_case} {result}")