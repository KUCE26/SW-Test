dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]

n, m = map(int, input().split())
r, c, d, k = map(int, input().split())
step = 0
while step < k:
    nr = r + dr[d]
    nc = c + dc[d]
    # ① 여기에 한 줄: 다음 칸이 작업장 밖인지 묻는 if 문을 : 까지 쓰세요
        break
    r = nr  # 안이면 실제로 이동
    c = nc
    step += 1
print(r, c, step)
