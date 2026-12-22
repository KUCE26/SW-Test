import heapq

# 다익스트라: (거리, 정점) 을 작은 거리부터 꺼냄
pq = []
dist = [-1] * (n + 1)  # -1 은 아직 모름
dist[start] = 0
heapq.heappush(pq, (0, start))
while pq:
    d, now = heapq.heappop(pq)
    if d > dist[now]:  # 옛 기록은 버림
        continue
    for next_node, weight in edge[now]:
        nd = d + weight
        if dist[next_node] == -1 or nd < dist[next_node]:
            dist[next_node] = nd
            heapq.heappush(pq, (nd, next_node))
