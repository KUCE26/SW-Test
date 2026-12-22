n, k = map(int, input().split())
w = list(map(int, input().split()))
answer = 0


def solve(idx, total):
    global answer
    if idx == n:
        if total == k:
            answer += 1
        return
    # ① 여기에 한 줄: idx 번 상자를 담고 다음 상자로
    solve(idx + 1, total)  # 담지 않고 다음 상자로


solve(0, 0)
print(answer)
