# SWEA 1224 - 계산기3

def my_push(s, item) :
    s.append(item)

def my_pop(s) :
    if len(s) == 0 :
        return
    else :
        return s.pop()

T = 10

for test_case in range(1,T+1) :
    n = int(input())
    data = list(map(str, input()))
    s1 = []
    s2 = []
    postfix = []

    for i in data :
        if i == "(" :
            my_push(s1, i)
        elif i == ")" :
            while True :
                temp = my_pop(s1)
                if temp == "(" :
                    break
                else :
                    postfix.append(temp)
        elif i == "*" :
            my_push(s1, i)
        elif i == "+" :
            while True :
                temp = my_pop(s1)
                if temp == "*" :
                    postfix.append(temp)
                else :
                    my_push(s1,temp)
                    my_push(s1, i)
                    break
        else :
            postfix.append(int(i))

    while len(s1) > 0 :
        temp = s1.pop()
        if temp != "(" :
            postfix.append(temp)

    for i in postfix :
        if i == "*" :
            op2 = my_pop(s2)
            op1 = my_pop(s2)
            op3 = op1 * op2
            my_push(s2, op3)
        elif i == "+" :
            op2 = my_pop(s2)
            op1 = my_pop(s2)
            op3 = op1 + op2
            my_push(s2, op3)
        else :
            my_push(s2, i)

    result = my_pop(s2)

    print(f"#{test_case} {result}")