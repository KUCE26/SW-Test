dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


def main():
    n, m, k, length = map(int, input().split())
    a = []
    pos = []  # 설치 지점의 위치
    for i in range(n):
        a.append(input())
        for j in range(m):
            if a[i][j] == "o":
                pos.append((i, j))
    p = len(pos)
    best = 0
    for mask in range(1 << p):
        used = 0
        lit = [[False] * m for i in range(n)]  # 경우마다 새로 시작
        for i in range(p):
            if not mask & (1 << i):
                continue
            used += 1
            pr, pc = pos[i]
            lit[pr][pc] = True
            for d in range(4):
                for t in range(1, length + 1):
                    r = pr + dr[d] * t
                    c = pc + dc[d] * t
                    if r < 0 or r >= n or c < 0 or c >= m or a[r][c] == "#":  # 빛이 막힘
                        break
                    lit[r][c] = True
        if used != k:  # 정확히 k개인 경우만
            continue
        count = 0
        for i in range(n):
            for j in range(m):
                if lit[i][j]:
                    count += 1
        if count > best:
            best = count
    print(best)


main()
