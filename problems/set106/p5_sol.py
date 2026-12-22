from collections import deque


def main():
    s, t, limit = map(int, input().split())
    dist = [-1] * (limit + 1)
    q = deque()
    dist[s] = 0
    q.append(s)
    while q:
        x = q.popleft()
        for y in (x + 3, x - 2, x * 2):
            if y < 0 or y > limit or dist[y] != -1:  # 범위 먼저
                continue
            dist[y] = dist[x] + 1
            q.append(y)
    print(dist[t])


main()
