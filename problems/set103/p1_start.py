dr = [-1, 0, 1, 0]  # 위, 오른쪽, 아래, 왼쪽
dc = [0, 1, 0, -1]

cmd = input()
r = 0
c = 0
d = 0
for i in range(len(cmd)):
    if cmd[i] == "R":
        # ① 여기에 한 줄: d 를 오른쪽으로 90도 돌리세요
    else:
        r += dr[d]  # 보는 방향으로 한 칸
        c += dc[d]
print(r, c, d)
