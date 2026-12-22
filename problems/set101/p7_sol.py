import sys


def main():
    input = sys.stdin.readline  # 줄이 많아서 빠른 입력 사용
    n, m, q = map(int, input().split())
    s = [[0] * (m + 1) for i in range(n + 1)]  # s[r][c]: (1,1)부터 (r,c)까지의 합
    for i in range(1, n + 1):
        row = list(map(int, input().split()))
        for j in range(1, m + 1):
            x = row[j - 1]
            s[i][j] = s[i - 1][j] + s[i][j - 1] - s[i - 1][j - 1] + x  # 겹친 부분 한 번 빼기
    out = []
    for i in range(q):
        r1, c1, r2, c2 = map(int, input().split())
        if r1 > r2:  # 작은 쪽이 앞에 오게
            r1, r2 = r2, r1
        if c1 > c2:
            c1, c2 = c2, c1
        out.append(s[r2][c2] - s[r1 - 1][c2] - s[r2][c1 - 1] + s[r1 - 1][c1 - 1])
    print("\n".join(map(str, out)))


main()
