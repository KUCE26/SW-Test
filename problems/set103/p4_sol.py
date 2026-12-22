n, c, k, t = map(int, input().split())
count = [0] * n
pos = 0
direction = 1
last = 0
jump = k % n  # 한 바퀴 넘는 만큼은 버림
for i in range(1, c + 1):
    count[pos] += 1
    last = pos + 1
    if i % t == 0:  # 작업을 배정한 뒤 방향 바꿈
        direction = -direction
    pos = (pos + direction * jump + n) % n  # 음수가 되지 않게 n 더하기
print(*count)
print(last)
