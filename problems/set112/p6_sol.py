import heapq
import sys

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요


def shortest(start, goal):
    dist = [-1] * (n + 1)
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, now = heapq.heappop(pq)
        if d > dist[now]:  # 옛 기록
            continue
        for next_node, c in edge[now]:
            nd = d + c
            if dist[next_node] == -1 or nd < dist[next_node]:
                dist[next_node] = nd
                heapq.heappush(pq, (nd, next_node))
    return dist[goal]


n, m, depot, store = map(int, input().split())
edge = [[] for i in range(n + 1)]
for i in range(m):
    a, b, c = map(int, input().split())
    edge[a].append((b, c))  # 한 방향
go = shortest(depot, store)
back = shortest(store, depot)
if go == -1 or back == -1:
    print(-1)
else:
    print(go + back)
