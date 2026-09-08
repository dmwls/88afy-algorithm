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

T = int(input())

for test_case in range(1,T+1) :
    data = list(map(str, input()))
    s = []
    counts = 0
    ifstr = 0
    cut = 0

    for i in data :
        if (ifstr%2) == 0 :
            if i == "'" :
                ifstr += 1
            elif i == '"' :
                ifstr += 1
            else :
                if i == "(" :
                    my_push("(")
                elif i == "{" :
                    my_push("{")
                elif i == ")" :
                    if my_pop() != "(" :
                        cut = 1
                elif i == "}" :
                    if my_pop() != "{" :
                        cut = 1

        else :
            if i == "'" :
                ifstr += 1
            elif i == '"' :
                ifstr += 1
            else :
                continue
    if cut == 0 :
        if counts == 0 :
            result = 1
        else :
            result = 0
    else :
        result = 0

    print(f"#{test_case} {result}")