n, m = map(int, input().split())
a = [input() for i in range(n)]
r, c = map(int, input().split())
cmd = input()
r -= 1  # 0부터 세기로 바꿈
c -= 1

skip = 0
for i in range(len(cmd)):
    nr = r
    nc = c
    if cmd[i] == "U":
        nr -= 1
    elif cmd[i] == "D":
        nr += 1
    elif cmd[i] == "L":
        nc -= 1
    else:
        nc += 1
    # 밖인지 먼저 보고 그다음 바위인지 검사
    if nr < 0 or nr >= n or nc < 0 or nc >= m or a[nr][nc] == "#":
        skip += 1
        continue
    r = nr
    c = nc
print(r + 1, c + 1, skip)
