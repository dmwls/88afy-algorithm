# SWEA 4871 - 그래프 경로

T = int(input())

for test_case in range(1,T+1) :
    v, e = map(int, input().split())
    graph = []
    result = 0

    for i in range(e) :
        a, b = map(int, input().split())

        if len(graph) != 0 :
            for j in range(len(graph)) :                
                for k in range(len(graph[j])) :
                    if (a == graph[j][k]) and (k == (len(graph[j]) - 1)) :
                        temp = graph[j][0:k+1] + [b]
                        graph.append(temp)
                    if (b == graph[j][k]) and (k < (len(graph[j]) - 1)) :
                        temp = [a] + graph[j][k:]
                        graph.append(temp)

        graph.append([a,b])

    for i in range(len(graph)) :
        for j in range(i+1,len(graph)) :
            if graph[i][-1] == graph[j][0] :
                graph.append(graph[i] + graph[j][1:])

    start, end = map(int, input().split())

    for i in range(len(graph)) :
        if result == 1 :
            break
        else :
            for j in range(len(graph[i])) :
                if result == 1 :
                    break
                else :
                    if graph[i][j] == start :
                        for k in range(j+1, len(graph[i])) :
                            if graph[i][k] == end :
                                result = 1
                                break

    print(f"#{test_case} {result}")