from collections import deque

dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]


def main():
    n, m, g = map(int, input().split())
    cmd = input()
    body = [[False] * m for i in range(n)]  # 차량이 있는 칸
    train = deque()
    train.appendleft((0, 0))
    body[0][0] = True
    d = 1

    for t in range(1, len(cmd) + 1):
        if cmd[t - 1] == "L":
            d = (d + 3) % 4
        if cmd[t - 1] == "R":
            d = (d + 1) % 4
        nr = train[0][0] + dr[d]
        nc = train[0][1] + dc[d]
        length = len(train)
        if t % g != 0:  # 늘어나지 않는 초: 꼬리를 먼저 비워요
            tail_r, tail_c = train.pop()
            body[tail_r][tail_c] = False
        if nr < 0 or nr >= n or nc < 0 or nc >= m or body[nr][nc]:
            print(t, length)
            return
        train.appendleft((nr, nc))  # 새 머리
        body[nr][nc] = True
    print(-1, len(train))


main()
