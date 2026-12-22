dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]


def main():
    n, t = map(int, input().split())
    a = [list(input()) for i in range(n)]
    r, c, d = map(int, input().split())
    r -= 1
    c -= 1

    arrows = "^>v<"  # 순서가 방향 번호와 같아요
    cells = 0
    while t > 0:
        t -= 1
        speed = min(3, 1 + cells // 2)  # 턴 시작에 한 번만 정함
        for step in range(speed):
            nr = r + dr[d]
            nc = c + dc[d]
            if nr < 0 or nr >= n or nc < 0 or nc >= n or a[nr][nc] == "#":
                d = (d + 1) % 4
                break  # 이번 턴 끝
            r = nr
            c = nc
            if a[r][c] == "*":
                cells += 1
                a[r][c] = "."
            for k in range(4):
                if a[r][c] == arrows[k]:
                    d = k
    print(r + 1, c + 1, cells)


main()
