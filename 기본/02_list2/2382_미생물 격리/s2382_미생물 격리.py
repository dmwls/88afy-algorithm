# SWEA 2382 - 미생물 격리

T = int(input())
#T = 1

for test_case in range(1,T+1) :
    n, m, k = map(int, input().split())
    #n,m,k = (7,2,9)
    #microbes = [[1,1,7,1],[2,1,7,1],[5,1,5,4],[3,2,8,4],[4,3,14,1],[3,4,3,3],[1,5,8,2],[3,5,100,1],[5,5,1,1]]
    toward_x = [0,0,0,-1,1]
    toward_y = [0,-1,1,0,0]
    result = 0
    microbes = []

    for i in range(k) :
        temp = list(map(int, input().split()))
        microbes.append(temp)

    for _ in range(m) :
        microbes_temp = []
        l = len(microbes)
        probe = list(range(l))
        field = []
        microbes_new = []

        for i in range(l) :
            microbe_temp = microbes[i]
            microbe_temp[0] += toward_y[microbe_temp[3]]
            microbe_temp[1] += toward_x[microbe_temp[3]]

            if microbe_temp[0] == 0 :
                microbe_temp[3] = 2
                microbe_temp[2] //= 2
            elif microbe_temp[0] == n-1 :
                microbe_temp[3] = 1
                microbe_temp[2] //= 2
            elif microbe_temp[1] == 0 :
                microbe_temp[3] = 4
                microbe_temp[2] //= 2
            elif microbe_temp[1] == n-1 :
                microbe_temp[3] = 3
                microbe_temp[2] //= 2

            microbes_temp.append(microbe_temp)
            field.append(microbe_temp[0:2])

        for a in probe :
            same_place = [a,]
            max_num = 0
            max_idx = a

            for b in range(a+1,l) :
                if field[a] == field[b] :
                    same_place.append(b)

            if len(same_place) != 1 :
                for c in same_place :
                    if microbes_temp[c][2] >= max_num :
                        max_num = microbes_temp[c][2]
                        max_idx = c

                for d in same_place :
                    if d != a :
                        microbes_temp[a][2] += microbes_temp[d][2]
                        probe.remove(d)

            microbes_temp[a][3] = microbes_temp[max_idx][3]

        for e in probe :
            microbes_new.append(microbes_temp[e])

        microbes = microbes_new

    for f in microbes :
        result += f[2]

    print(f"#{test_case} {result}")