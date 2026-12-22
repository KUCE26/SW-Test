from collections import deque

n, k = map(int, input().split())
q = deque(map(int, input().split()))
for t in range(k):
    q.append(q.popleft())
while q:
    print(q.popleft(), end=" ")
print()
