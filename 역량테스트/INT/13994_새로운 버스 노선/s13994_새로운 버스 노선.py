# SWEA 13994 - 새로운 버스 노선

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    bus_list = []
    last_stop = 1

    for _ in range(n):
        line = list(map(int, input().split()))
        last_stop = max(last_stop, line[2])
        bus_list.append(line)

    bus_count = [0]*(last_stop+1)

    for bus in bus_list:
        if bus[0] == 1:
            for i in range(bus[1], bus[2]+1):
                bus_count[i] += 1
        elif bus[0] == 2:
            for i in range(bus[1], bus[2]+1,2):
                bus_count[i] += 1
        else :
            for i in range(bus[1],bus[2]+1):
                if bus[1]%2 == 0:
                    if i%4 == 0:
                        bus_count[i] += 1
                else :
                    if (i%3 == 0) and (i%10 != 0) :
                        bus_count[i] += 1
                    

    print(f"#{test_case} {max(bus_count)}")