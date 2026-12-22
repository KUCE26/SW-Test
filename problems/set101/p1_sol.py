n, m = map(int, input().split())
for i in range(n):
    row = list(map(int, input().split()))
    total = 0  # 줄마다 새로 0부터
    for j in range(m):
        x = row[j]
        total += x
    print(total)  # 한 줄이 끝나면 출력
