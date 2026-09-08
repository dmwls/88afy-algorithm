# SWEA 1218 - 괄호 짝짓기

# SWEA 26930 - 코드 편집기의 괄호 짝 검사

def my_push(item):
    global counts
    s.append(item)
    counts += 1

def my_pop():
    global counts
    global cut
    counts -= 1
    if len(s) == 0 :
        cut = 1
        return cut
    else :
        return s.pop()

T = 10

for test_case in range(1,T+1) :
    n = int(input())
    data = list(map(str, input()))
    s = []
    counts = 0
    cut = 0

    for i in data :
        if i == "(" :
            my_push("(")
        elif i == "{" :
            my_push("{")
        elif i == "[" :
            my_push("[")
        elif i == "<" :
            my_push("<")
        elif i == ")" :
            if my_pop() != "(" :
                cut = 1
        elif i == "}" :
            if my_pop() != "{" :
                cut = 1
        elif i == "]" :
            if my_pop() != "[" :
                cut = 1
        elif i == ">" :
            if my_pop() != "<" :
                cut = 1

    if cut == 0 :
        if counts == 0 :
            result = 1
        else :
            result = 0
    else :
        result = 0

    print(f"#{test_case} {result}")