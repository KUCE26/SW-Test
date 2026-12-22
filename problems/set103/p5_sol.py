n, m = map(int, input().split())
a = [list(input()) for i in range(n)]  # 글자를 바꿀 수 있게 리스트로

for c in range(m):
    bottom = n - 1  # 다음 상자가 놓일 행
    for r in range(n - 1, -1, -1):  # 아래에서 위로
        if a[r][c] == "#":
            bottom = r - 1  # 선반 바로 위부터 다시 쌓기
        elif a[r][c] != ".":
            box = a[r][c]
            a[r][c] = "."
            a[bottom][c] = box  # 제자리여도 안전
            bottom -= 1
for i in range(n):
    print("".join(a[i]))
