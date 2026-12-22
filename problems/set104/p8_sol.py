def main():
    n = int(input())
    h = list(map(int, input().split()))
    ans = [-1] * n
    waiting = []  # 아직 답이 없는 번호 (높이는 위로 갈수록 작거나 같아요)
    for i in range(2 * n):
        cur = i % n  # 두 바퀴 돌기
        while waiting and h[waiting[-1]] < h[cur]:
            ans[waiting[-1]] = i - waiting[-1]
            waiting.pop()
        if i < n:
            waiting.append(i)
    print(*ans)


main()
