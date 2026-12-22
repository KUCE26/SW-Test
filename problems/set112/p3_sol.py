import heapq

n, k = map(int, input().split())
values = list(map(int, input().split()))
keep = []  # 가장 큰 K개만 보관
answers = []  # 출력이 많아 모아서 한 번에
for value in values:
    heapq.heappush(keep, value)
    if len(keep) > k:
        heapq.heappop(keep)  # 가장 작은 것 탈락
    if len(keep) < k:
        answers.append(-1)
    else:
        answers.append(keep[0])
print(*answers)
