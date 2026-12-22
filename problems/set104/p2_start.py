from collections import deque

n, k = map(int, input().split())
q = deque(map(int, input().split()))
for t in range(k):
    # ① 맨 앞 프로세스를 맨 뒤로 보내세요
while q:
    print(q.popleft(), end=" ")
print()
