n, k = map(int, input().split())

# Please write your code here.
from collections import deque
q = deque(range(1,n+1))
result = []
while q :
    for i in range(k-1) :
        q.append(q.popleft())
    result.append(q.popleft())

print(' '.join(map(str, result)))
