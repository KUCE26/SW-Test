import heapq
import sys

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요

n, m, k = map(int, input().split())
isOffice = [False] * (n + 1)
if k > 0:  # K 가 0이면 발급소 줄이 없어요
    for office in map(int, input().split()):
        isOffice[office] = True
edge = [[] for i in range(n + 1)]
for i in range(m):
    a, b, c = map(int, input().split())
    edge[a].append((b, c))
    edge[b].append((a, c))
# 상태 번호 = 도시 * 3 + 할인권 (0: 없음, 1: 가짐, 2: 씀)
dist = [-1] * ((n + 1) * 3)
start = 1 * 3 + (1 if isOffice[1] else 0)
dist[start] = 0
pq = [(0, start)]
while pq:
    d, state = heapq.heappop(pq)
    node = state // 3
    coupon = state % 3
    if d > dist[node * 3 + coupon]:
        continue
    for next_node, price in edge[node]:
        for use in range(2):
            if use == 1 and coupon != 1:  # 가지고 있어야 사용
                continue
            if use == 1:
                nd = d + price // 2
                after = 2
            else:
                nd = d + price
                after = coupon
            if after == 0 and isOffice[next_node]:  # 발급소에서 받기
                after = 1
            state = next_node * 3 + after
            if dist[state] == -1 or nd < dist[state]:
                dist[state] = nd
                heapq.heappush(pq, (nd, state))
answer = -1
for c in range(3):
    d = dist[n * 3 + c]
    if d != -1 and (answer == -1 or d < answer):
        answer = d
print(answer)
