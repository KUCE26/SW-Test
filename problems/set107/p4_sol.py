n, k = map(int, input().split())
num = list(map(int, input().split()))
pick = [0] * 20


def solve(start, cnt):
    if cnt == k:
        print(*pick[:k])
        return
    for i in range(start, n):
        pick[cnt] = num[i]
        solve(i + 1, cnt + 1)  # 다음에는 i 뒤의 제품만 골라요


num.sort()  # 정렬해 두면 출력 순서가 저절로 맞아요
solve(0, 0)
