n, w, s = map(int, input().split())
weight = []
capacity = []
for i in range(n):
    x, y = map(int, input().split())
    weight.append(x)
    capacity.append(y)

count = 0
for mask in range(1, 1 << n):  # 1부터: 빈 조합 제외
    ws = 0
    ss = 0
    for i in range(n):
        if mask & (1 << i):
            ws += weight[i]
            ss += capacity[i]
    if ws <= w and ss >= s:  # 두 조건을 모두 만족
        count += 1
print(count)
