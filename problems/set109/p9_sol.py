n, d, k, b = map(int, input().split())
room = [0] * 1005  # 시간마다 더 처리할 수 있는 작업 수
for t in range(1, d + 1):
    room[t] = k
# 점검 시간이 없으면 둘째 줄은 0 하나예요
for t in map(int, input().split()):
    if t > 0:
        room[t] = 0  # 점검 시간
job = []  # (점수, 마감)
for i in range(n):
    deadline, p = map(int, input().split())
    job.append((p, deadline))
job.sort(reverse=True)  # 점수가 큰 것부터
total = 0
for p, deadline in job:
    # 마감 안에서 가장 늦은 빈 시간에 넣기
    for t in range(deadline, 0, -1):
        if room[t] > 0:
            room[t] -= 1
            total += p
            break
print(total)
