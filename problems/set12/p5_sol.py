import sys

data = sys.stdin.read().split()  # 줄바꿈이 섞여 있어도 한 번에 읽기
n = int(data[0])
cnt = {}
for i in range(n):
    w = data[i + 1]
    cnt[w] = cnt.get(w, 0) + 1
for key in sorted(cnt):
    print(key, cnt[key])
