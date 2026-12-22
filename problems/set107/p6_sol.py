n = int(input())
blocked = [list(map(int, input().split())) for i in range(n)]
col = [False] * 10
diag1 = [False] * 20
diag2 = [False] * 20
answer = 0


def solve(r):
    global answer
    if r == n:
        answer += 1
        return
    for c in range(n):
        if blocked[r][c] == 1:
            continue
        if col[c] or diag1[r + c] or diag2[r - c + n]:  # 열과 두 대각선 검사
            continue
        col[c] = diag1[r + c] = diag2[r - c + n] = True
        solve(r + 1)
        col[c] = diag1[r + c] = diag2[r - c + n] = False  # 되돌리기


solve(0)
print(answer)
