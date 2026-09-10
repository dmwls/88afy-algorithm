# SWEA 4874 - Forth

def my_push(item) :
    s.append(item)

def my_pop() :
    if len(s) == 0 :
        return
    else :
        return s.pop()


T = int(input())

for test_case in range(1,T+1) :
    data = list(map(str, input().split()))
    s = []
    result = 0

    for i in data :
        if i == "*" :
            if len(s) >= 2 :
                op2 = my_pop()
                op1 = my_pop()
                op3 = op1 * op2
                my_push(op3)
            else :
                result = 'error'
                break
        elif i == "/" :
            if len(s) >= 2 :
                op2 = my_pop()
                op1 = my_pop()
                op3 = op1 // op2
                my_push(op3)
            else :
                result = 'error'
                break
        elif i == "+" :
            if len(s) >= 2 :
                op2 = my_pop()
                op1 = my_pop()
                op3 = op1 + op2
                my_push(op3)
            else :
                result = 'error'
                break
        elif i == "-" :
            if len(s) >= 2 :
                op2 = my_pop()
                op1 = my_pop()
                op3 = op1 - op2
                my_push(op3)
            else :
                result = 'error'
                break
        elif i == "." :
            break
        else :
            my_push(int(i))

    if (len(s) == 1) and (result != 'error') :
        result = my_pop()
    else :
        result = 'error'

    print(f"#{test_case} {result}")