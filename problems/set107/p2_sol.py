n, k = map(int, input().split())
w = list(map(int, input().split()))
answer = 0


def solve(idx, total):
    global answer
    if idx == n:
        if total == k:
            answer += 1
        return
    solve(idx + 1, total + w[idx])
    solve(idx + 1, total)  # 담지 않고 다음 상자로


solve(0, 0)
print(answer)
