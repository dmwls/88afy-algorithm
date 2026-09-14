# SWEA 5215 - 햄버거 다이어트

def generate_hamberger():
    def backtrack(idx, th, kh):
        if idx >= n :
            if sum(kh) <= l :
                ts.append(sum(th))
            return
        th.append(taste[idx])
        kh.append(kacl[idx])
        backtrack(idx+1, th, kh)
        th.pop()
        kh.pop()
        backtrack(idx+1, th, kh)

    th = []
    kh = []
    backtrack(0,th,kh)
    return


T = int(input())

for test_case in range(1,T+1) :
    n, l = map(int, input().split())
    taste = []
    kcal = []

    for _ in range(n) :
        t, k = map(int, input().split())
        taste.append(t)
        kcal.append(k)

    ts = []
    generate_hamberger()
    answer = max(ts)

    print("#{} {}".format(test_case, answer))